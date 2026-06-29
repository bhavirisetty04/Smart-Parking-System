import serial
import time
import cv2
import os
import threading
import pandas as pd
import google.generativeai as genai
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# ===========================================================
# CONFIGURATION
# ===========================================================
PORT = "COM PORT"             # Change to your Arduino port
BAUD_RATE = 9600              # Set your baud rate as per your system
CAPTURE_PATH = "parking_records" # Set your preferred file name
CSV_FILE = os.path.join(CAPTURE_PATH, "parking_log.csv")

EMAIL = "gmail"     # Enter your mail id
APP_PASSWORD = "API Key Password"         # Place your API key password
DRIVE_FOLDER_EMAIL = None  # Optional (if Drive folder email exists)

GEMINI_API_KEY = "API key"  # API key

# ===========================================================
# INITIAL SETUP
# ===========================================================
if not os.path.exists(CAPTURE_PATH):
    os.makedirs(CAPTURE_PATH)

arduino = serial.Serial(PORT, BAUD_RATE, timeout=1)
time.sleep(2)

genai.configure(api_key=GEMINI_API_KEY)
print("🚗 Automated Smart Parking System Started")
print("🔹 Listening for Arduino events...\n")

running = True
active_cars = {}  # license_plate → entry_time


# ===========================================================
# Helper Functions
# ===========================================================
def capture_image(event_name):
    """Capture image from webcam."""
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    filename = f"{event_name}_{int(time.time())}.jpg"
    filepath = os.path.join(CAPTURE_PATH, filename)
    if ret:
        cv2.imwrite(filepath, frame)
        print(f"📸 Captured image: {filepath}")
    cap.release()
    cv2.destroyAllWindows()
    return filepath if ret else None


def extract_number_plate(image_path):
    """Use Gemini AI to read the number plate from image."""
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = "Extract the vehicle number plate text from this image. Return only the number."
        response = model.generate_content([prompt, {"mime_type": "image/jpeg", "data": open(image_path, "rb").read()}])
        plate = response.text.strip()
        print(f"🔍 Detected Number Plate: {plate}")
        return plate
    except Exception as e:
        print(f"⚠️ Plate detection failed: {e}")
        return "UNKNOWN"


def log_to_csv(plate, event, fee=0):
    """Add log to CSV."""
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame([[plate, event, now, fee]], columns=["NumberPlate", "Event", "Timestamp", "Fee"])
    if not os.path.exists(CSV_FILE):
        df.to_csv(CSV_FILE, index=False)
    else:
        df.to_csv(CSV_FILE, mode="a", header=False, index=False)


def calculate_fee(entry_time, exit_time):
    """Simple fee calculation: ₹10 per minute."""
    t1 = time.mktime(time.strptime(entry_time, "%Y-%m-%d %H:%M:%S"))
    t2 = time.mktime(time.strptime(exit_time, "%Y-%m-%d %H:%M:%S"))
    minutes = max(1, int((t2 - t1) / 60))
    return minutes * 10


def send_email():
    """Send CSV file to Google Drive (via email)."""
    try:
        if not os.path.exists(CSV_FILE):
            print("⚠️ No CSV file found to upload.")
            return
        msg = MIMEMultipart()
        msg["From"] = EMAIL
        msg["To"] = DRIVE_FOLDER_EMAIL or EMAIL
        msg["Subject"] = "Parking System Records"

        body = "Attached are the parking entry, exit, and billing records."
        msg.attach(MIMEText(body, "plain"))

        attachment = open(CSV_FILE, "rb")
        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f'attachment; filename="parking_log.csv"')
        msg.attach(part)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("✅ Records emailed successfully to Google Drive.")
    except Exception as e:
        print(f"⚠️ Email upload failed: {e}")


# ===========================================================
# MAIN SERIAL LISTENER
# ===========================================================
def serial_listener():
    global running
    while running:
        try:
            if arduino.in_waiting > 0:
                data = arduino.readline().decode("utf-8").strip()
                if not data:
                    continue

                print(f"📩 {data}")

                # ENTRY EVENT
                if data == "ENTRY_DETECTED":
                    img_path = capture_image("entry")
                    plate = extract_number_plate(img_path)
                    active_cars[plate] = time.strftime("%Y-%m-%d %H:%M:%S")
                    log_to_csv(plate, "ENTRY")
                    print(f"🚘 Car {plate} entered at {active_cars[plate]}")

                # EXIT EVENT
                elif data == "EXIT_DETECTED":
                    img_path = capture_image("exit")
                    plate = extract_number_plate(img_path)
                    if plate in active_cars:
                        entry_time = active_cars[plate]
                        exit_time = time.strftime("%Y-%m-%d %H:%M:%S")
                        fee = calculate_fee(entry_time, exit_time)
                        print(f"💰 Parking Fee for {plate}: ₹{fee}")
                        log_to_csv(plate, "EXIT", fee)
                        del active_cars[plate]
                    else:
                        print("⚠️ Unknown vehicle at exit.")
                        log_to_csv("UNKNOWN", "EXIT")

                elif data.startswith("RFID:"):
                    print("💳 RFID card detected.")

                elif data == "PAYMENT_SUCCESS":
                    print("✅ Payment complete, gate opened.")

        except Exception as e:
            print(f"⚠️ Serial error: {e}")
            break
        time.sleep(0.1)


# ===========================================================
# USER INPUT THREAD
# ===========================================================
def user_input_listener():
    global running
    while running:
        cmd = input().strip().lower()
        if cmd == "close":
            print("🛑 Closing system & emailing records...")
            send_email()
            running = False
            break


# ===========================================================
# START SYSTEM
# ===========================================================
serial_thread = threading.Thread(target=serial_listener, daemon=True)
input_thread = threading.Thread(target=user_input_listener, daemon=True)
serial_thread.start()
input_thread.start()

while running:
    time.sleep(0.1)

arduino.close()
print("✅ System stopped.")

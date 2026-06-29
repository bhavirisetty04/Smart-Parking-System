# 🚗 Smart Parking System

> An IoT-based Smart Parking System that automates vehicle detection, license plate recognition, parking duration tracking, billing, RFID payment verification, and barrier gate control using Arduino Uno and Python.

---

# 📖 Table of Contents

* Description
* Features
* System Architecture
* Hardware Requirements
* Wiring Schematic
* Software Requirements
* Software Setup Instructions
* Project Structure
* Usage Guide
* Billing Logic
* Working Principle
* Future Improvements
* Contributors
* License

---

# 📌 Description

The **Smart Parking System** is an IoT-based automation project developed to eliminate manual parking operations in commercial parking areas.

The system automatically:

* Detects vehicles using IR sensors
* Recognizes license plates using OpenCV
* Records entry time
* Stores parking records in the cloud
* Calculates parking fees automatically
* Accepts RFID-based payment
* Opens and closes parking gates using servo motors

The project combines **Arduino Uno**, **Python**, **OpenCV**, **RFID**, and **Cloud Storage** to create an intelligent parking management solution.

---

# ✨ Features

* 🚗 Automatic vehicle detection
* 📷 License Plate Recognition (LPR)
* ⏱ Parking duration calculation
* 💰 Automated billing
* 💳 RFID payment verification
* 🚧 Automatic gate control
* ☁ Cloud database logging
* 📊 User Interface
* 🔄 Arduino-PC serial communication
* 📈 Real-time parking monitoring

---

# 🏗 System Architecture

```
Vehicle
   │
IR Sensor
   │
Arduino Uno
   │
USB Serial Communication
   │
Python Application
   │
├── OpenCV LPR
├── Billing Engine
├── Cloud Database
├── User Interface
└── RFID Verification
   │
Servo Motor
   │
Gate Opens / Closes
```

---

# 🔧 Hardware Requirements

| Component                | Quantity    |
| ------------------------ | ----------- |
| Arduino Uno R3           | 1           |
| IR Sensors               | 2           |
| RC522 RFID Reader        | 1           |
| RFID Card/Tag            | 1           |
| Servo Motors (SG90)      | 2           |
| Laptop Webcam            | 1           |
| Breadboard               | 1           |
| Jumper Wires             | As Required |
| USB Cable                | 1           |
| External 5V Power Supply | 1           |

---

# 🔌 Wiring Schematic

## RFID RC522 → Arduino Uno

| RFID Pin | Arduino Pin |
| -------- | ----------- |
| SDA (SS) | D10         |
| RST      | D9          |
| MOSI     | D11         |
| MISO     | D12         |
| SCK      | D13         |
| 3.3V     | 3.3V        |
| GND      | GND         |

> **Important:** Power the RC522 module using **3.3V only**.

---

## IR Sensors → Arduino Uno

| Sensor       | Arduino Pin |
| ------------ | ----------- |
| Entry IR OUT | D2          |
| Exit IR OUT  | D3          |
| VCC          | 5V          |
| GND          | GND         |

---

## Servo Motors → Arduino Uno

| Servo            | Arduino Pin   |
| ---------------- | ------------- |
| Entry Gate Servo | D6            |
| Exit Gate Servo  | D5            |
| VCC              | External 5V   |
| GND              | Common Ground |

---

## Communication

* Arduino ↔ PC via USB Serial
* Webcam ↔ PC
* RFID ↔ Arduino
* Servo ↔ Arduino

---

# 💻 Software Requirements

* Python 3.10+
* Arduino IDE
* OpenCV
* PySerial
* NumPy
* Google Sheets / Cloud Database
* Git

---

# ⚙ Software Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/Smart-Parking-System.git
cd Smart-Parking-System
```

## 2. Install Python Packages

```bash
pip install opencv-python
pip install pyserial
pip install numpy
```

Or

```bash
pip install -r requirements.txt
```

## 3. Upload Arduino Code

* Open Arduino IDE
* Select Arduino Uno
* Select COM Port
* Upload the Arduino sketch

## 4. Connect Hardware

* Connect RFID module
* Connect IR sensors
* Connect Servo motors
* Connect USB cable

## 5. Run Python Application

```bash
python Parking.py
```

---

# 📂 Project Structure

```
Smart-Parking-System
│
├── Arduino_Code
│     └── SmartParking.ino
│
├── Python_Code
│     ├── Parking.py
│     ├── LPR.py
│     └── Billing.py
│
├── Images
│
├── Circuit_Diagram
│
├── Documentation
│
├── requirements.txt
│
└── README.md
```

---

# 🚀 Usage Guide

### Entry Process

1. Vehicle approaches entry gate.
2. IR sensor detects the vehicle.
3. Arduino sends signal to Python.
4. Webcam captures image.
5. OpenCV recognizes number plate.
6. Entry time stored in database.
7. Entry gate opens automatically.
8. Gate closes after vehicle enters.

---

### Exit Process

1. Vehicle reaches exit gate.
2. Exit IR sensor detects vehicle.
3. Number plate recognized.
4. Entry record retrieved.
5. Parking duration calculated.
6. Parking fee generated.
7. User taps RFID card.
8. Payment verified.
9. Exit gate opens.
10. Database updated.

---

# 💰 Billing Logic

| Parking Duration        | Fee |
| ----------------------- | --- |
| First 120 Seconds       | ₹10 |
| Every Additional Minute | ₹10 |

---

# 🔄 Working Principle

```
Vehicle Arrives
       │
IR Sensor Detects
       │
Arduino Sends Signal
       │
Webcam Captures Image
       │
License Plate Recognition
       │
Store Entry Time
       │
Gate Opens
       │
Parking Duration
       │
Exit Detection
       │
Calculate Fee
       │
RFID Payment
       │
Gate Opens
       │
Update Database
```

---

# 📊 Results

* Successful automated parking management
* Fast vehicle processing (<10 seconds)
* Accurate billing
* Stable serial communication
* High LPR accuracy
* Reliable RFID payment simulation

---

# 🚀 Future Improvements

* Raspberry Pi-based standalone system
* Real-time slot detection using ultrasonic sensors
* Mobile application
* UPI/Card payment integration
* Cloud dashboard
* Live parking availability
* AI-based analytics
* CCTV surveillance integration

---

# 🛠 Technologies Used

* Arduino Uno
* Python
* OpenCV
* PySerial
* RFID RC522
* Servo Motor
* IR Sensor
* Google Sheets
* Git & GitHub

---

# 👨‍💻 Contributors

**B. Sachithanand**

**V. Mokshagna**

Department of Electronics and Communication Engineering

SRM University AP

---

# 📜 License

This project is developed for educational and academic purposes.

Feel free to fork, improve, and contribute.

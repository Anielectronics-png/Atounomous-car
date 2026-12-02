echo "# Atounomous-car" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Anielectronics-png/Atounomous-car.git
git push -u origin main
# 🚘 ESP32 4WD Autonomous Radar Rover (MicroPython)

An autonomous 4-wheel-drive obstacle-avoiding robot powered by an **ESP32** running **MicroPython**. It uses a front servo-mounted ultrasonic radar to scan for open paths and a rear ultrasonic bumper sensor to prevent backing into walls.

## 🛠️ Hardware & Parts List
* **Microcontroller:** ESP32 (38-Pin) + Screw Terminal Breakout Shield
* **Motor Driver:** HiLetgo L298N Dual H-Bridge Module
* **Voltage Regulation:** LM2596 DC-to-DC Buck Converter (calibrated to `4.95V`)
* **Sensors:** 2x HC-SR04 Ultrasonic Distance Sensors (Front Radar + Rear Bumper)
* **Actuators:** 2x SG90/MG90S Micro Servos + 4x TT DC Gear Motors
* **Power Supply:** 8xAA Battery Pack (~12V)

## 🔌 Pinout & Wiring Map

### Power Architecture (Isolated Dual-Rail)
* **12V Motor Rail:** 8xAA Battery Pack (`12V` & `GND`) ➔ L298N `12V` & `GND`
* **5V Logic & Servo Rail:** 8xAA Battery Pack ➔ LM2596 (`IN+` / `IN-`) ➔ Calibrated `4.95V` (`OUT+` / `OUT-`) ➔ ESP32 Shield `5V` & `GND`, Servos, and Ultrasonic Sensors
* **Common Ground:** L298N `GND`, LM2596 `OUT-`, and ESP32 Shield `GND` bridged together

### GPIO Connections

| Component | Pin / Wire | ESP32 Shield Pin |
| :--- | :--- | :--- |
| **L298N Left Motors** | `IN1` / `IN2` | `P5` / `P18` |
| **L298N Right Motors** | `IN3` / `IN4` | `P22` / `P21` |
| **Front Ultrasonic** | `TRIG` / `ECHO` | `P23` / `P14` |
| **Rear Ultrasonic** | `TRIG` / `ECHO` | `P25` / `P26` |
| **Front & Rear Servos** | Signal (`PWM`) | `P32` / `P33` |

## 🧠 Key Engineering Lessons
* **Common Ground Bridge:** Connecting ground across the microcontroller, buck converter, and motor driver prevents floating signal back-feed.
* **Dedicated Buck Converter:** Using an external `LM2596` calibrated to `4.95V` protects the ESP32 from voltage spikes and prevents brownouts when servos move.
* **Soft-Start PWM Ramping:** Gradually ramping motor duty cycle avoids sudden current spikes from AA batteries when all 4 motors start together.

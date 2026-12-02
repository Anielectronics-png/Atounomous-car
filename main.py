from machine import Pin, PWM, time_pulse_us
import time

led = Pin(2, Pin.OUT)

# 1. 3-second Thonny escape window on startup
for _ in range(6):
    led.value(1); time.sleep(0.25)
    led.value(0); time.sleep(0.25)

# 2. Ultrasonic & Servo Pins (AITRIP Shield)
TRIG_FRONT = Pin(23, Pin.OUT)
ECHO_FRONT = Pin(14, Pin.IN)   # Switched from P12 to P14

TRIG_BACK  = Pin(25, Pin.OUT)
ECHO_BACK  = Pin(26, Pin.IN)

servo_front = PWM(Pin(32), freq=50)
servo_back  = PWM(Pin(33), freq=50)

# 3. L298N Motor Control Pins
m_left_fwd  = PWM(Pin(5), freq=1000)
m_left_rev  = PWM(Pin(18), freq=1000)
m_right_fwd = PWM(Pin(22), freq=1000)
m_right_rev = PWM(Pin(21), freq=1000)

SPEED = 800
is_moving_forward = False

def drive(action, speed=SPEED):
    global is_moving_forward
    if action == "FORWARD":
        if not is_moving_forward:
            for s in range(450, speed + 1, 70):
                m_left_fwd.duty(s);  m_left_rev.duty(0)
                time.sleep(0.03)
                m_right_fwd.duty(s); m_right_rev.duty(0)
                time.sleep(0.03)
            is_moving_forward = True
        m_left_fwd.duty(speed);  m_left_rev.duty(0)
        m_right_fwd.duty(speed); m_right_rev.duty(0)
    elif action == "REVERSE":
        is_moving_forward = False
        m_left_fwd.duty(0);      m_left_rev.duty(speed)
        m_right_fwd.duty(0);     m_right_rev.duty(speed)
    elif action == "LEFT":
        is_moving_forward = False
        m_left_fwd.duty(0);      m_left_rev.duty(speed)
        m_right_fwd.duty(speed); m_right_rev.duty(0)
    elif action == "RIGHT":
        is_moving_forward = False
        m_left_fwd.duty(speed);  m_left_rev.duty(0)
        m_right_fwd.duty(0);     m_right_rev.duty(speed)
    else:
        is_moving_forward = False
        m_left_fwd.duty(0);      m_left_rev.duty(0)
        m_right_fwd.duty(0);     m_right_rev.duty(0)

def set_servo(servo, angle):
    angle = max(0, min(180, angle))
    duty = int(26 + (angle / 180) * 97)
    servo.duty(duty)

def get_distance(trig, echo):
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    return (duration * 0.0343) / 2 if duration > 0 else 999.0

def safe_reverse(duration_sec):
    steps = int(duration_sec / 0.05)
    drive("REVERSE")
    for _ in range(steps):
        if get_distance(TRIG_BACK, ECHO_BACK) <= 20.0:
            break
        time.sleep(0.05)
    drive("STOP")

def scan_step(angle):
    set_servo(servo_front, angle)
    time.sleep(0.015)
    front_dist = get_distance(TRIG_FRONT, ECHO_FRONT)

    if front_dist <= 25.0:
        led.value(1)
        drive("STOP")
        time.sleep(0.15)

        set_servo(servo_front, 150)
        time.sleep(0.25)
        left_dist = get_distance(TRIG_FRONT, ECHO_FRONT)

        set_servo(servo_front, 30)
        time.sleep(0.25)
        right_dist = get_distance(TRIG_FRONT, ECHO_FRONT)

        set_servo(servo_front, 90)

        safe_reverse(0.45)
        time.sleep(0.1)

        if left_dist > right_dist:
            drive("LEFT")
        else:
            drive("RIGHT")
        time.sleep(0.4)
        drive("STOP")
        led.value(0)
    else:
        drive("FORWARD")

drive("STOP")
set_servo(servo_front, 90)
set_servo(servo_back, 90)

while True:
    for angle in range(45, 136, 4):
        scan_step(angle)
    for angle in range(135, 44, -4):
        scan_step(angle)

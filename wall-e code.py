from machine import Pin, PWM, time_pulse_us
import neopixel
import time


SCAN_SERVO_PIN = 18
AIM_SERVO_PIN  = 19
TRIG_PIN = 5
ECHO_PIN = 34
LED_PIN = 23
BUZZER_PIN = 25
LASER_PIN = 26
LED_COUNT = 16


scan_servo = PWM(Pin(SCAN_SERVO_PIN), freq=50)
aim_servo  = PWM(Pin(AIM_SERVO_PIN),  freq=50)

trig = Pin(TRIG_PIN, Pin.OUT)
echo = Pin(ECHO_PIN, Pin.IN)

ring = neopixel.NeoPixel(Pin(LED_PIN), LED_COUNT)


buzzer = PWM(Pin(BUZZER_PIN))
buzzer.freq(500)
buzzer.duty(0)   

laser = Pin(LASER_PIN, Pin.OUT)
laser.off()


def set_servo(servo, angle):
    duty = int(40 + (angle / 180) * 75)
    servo.duty(duty)

def distance_cm():
    trig.off()
    time.sleep_us(2)
    trig.on()
    time.sleep_us(10)
    trig.off()

    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:
        return None
    return (duration * 0.0343) / 2

def ring_color(color):
    for i in range(LED_COUNT):
        ring[i] = color
    ring.write()

def beep_interval(times=5, on=0.15, off=0.25):
    for _ in range(times):
        buzzer.duty(512)   
        time.sleep(on)
        buzzer.duty(0)     
        time.sleep(off)


while True:
    ring_color((0, 0, 20))  
    laser.off()
    buzzer.duty(0)

    for angle in range(0, 181, 1):
        set_servo(scan_servo, angle)
        time.sleep(0.03)

        d = distance_cm()
        if d is not None and d < 15:
            
            set_servo(aim_servo, angle)

            laser.on()
            ring_color((255, 0, 0))

            beep_interval()   

            time.sleep(1)
            ring_color((0, 0, 0))
            laser.off()
            buzzer.duty(0)
            break
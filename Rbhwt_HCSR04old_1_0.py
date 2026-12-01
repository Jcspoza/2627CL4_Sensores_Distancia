# Taller Programación y Robótica en CMM BML – 2026-2027
# Lesson / Project : Sensores de distancia - HCSR04
# Goal : Basic HW test de un sensor de distancia HCSR04 - ANTICUADO
# Hardware platform: Pico _,2, 2W & W / funciona igual sin cambios
# Montaje #1 : Vcc = +3,3vol / GDN - GND / Triger - GPIO12 / Echo GPIO13
# Librerias : machine -> Pin y time.sleep
# Ref librerias: no
# Autor y Fecha: https://github.com/Jcspoza - 2026 11
# Licencia : CC BY-NC-SA 4.0
# References
# 1- https://dmccreary.github.io/learning-micropython/chapters/09-temp-distance-sensors/#ir-distance-sensors

# Informative block - Start
p_ucontroler = "Pico _,W,2,2W"
p_HWdesc = "Sensor distancia HCSR04 Trigger GPIO12, Echo GPIO13 // 3,3 volt"
p_keyLib = "NO only machine & time"
p_project = "Basic HW test Ultrasonic distance HCSR04"
p_file = "Rbhwt_HCSR04old_1_0"
p_version = "1.0"
print(f"Project: {p_project} - Version: {p_version}")
print(f"Extra HW & connections : {p_HWdesc}")
print(f"Key library : {p_keyLib}")
print(f"Fichero del script : {p_file}")
print(f"Valid for Microcontroler: {p_ucontroler}")
# Informative block - End

import machine
import utime

# Define the pins connected to the sensor
TRIG = machine.Pin(12, machine.Pin.OUT)
ECHO = machine.Pin(13, machine.Pin.IN)

def measure_distance():
    # Ensure the trigger pin is low
    TRIG.low()
    utime.sleep_us(2)
    # Send a 10µs pulse to trigger the measurement
    TRIG.high()
    utime.sleep_us(10)
    TRIG.low()

    # Wait for the echo pin to go high (start of echo pulse)
    while ECHO.value() == 0:
        pass
    start_time = utime.ticks_us()

    # Wait for the echo pin to go low (end of echo pulse)
    while ECHO.value() == 1:
        pass
    end_time = utime.ticks_us()

    # Calculate the duration of the echo pulse
    duration = utime.ticks_diff(end_time, start_time)

    # Calculate the distance (speed of sound is 34300 cm/s)
    distance = (duration * 0.0343) / 2
    return distance

while True:
    dist = measure_distance()
    print("Distance: {:.2f} cm".format(dist))
    utime.sleep(0.5)

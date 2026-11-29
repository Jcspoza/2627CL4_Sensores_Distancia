# Taller Programación y Robótica en CMM BML – 2026-2027
# Lesson / Project : Sensores de distancia - IR
# Goal : Basic HW test de un sensor de distancia KY-032
# Hardware platform: Pico _,2, 2W & W / funciona igual sin cambios
# Montaje #1 : Vcc = +3,3vol / GDN - GND / Signal - GPIO16
# Librerias : machine -> Pin y tiem.sleep
# Ref librerias: no
# Autor y Fecha: https://github.com/Jcspoza - 2026 11
# Licencia : CC BY-NC-SA 4.0
# References
# 1- https://dmccreary.github.io/learning-micropython/chapters/09-temp-distance-sensors/#ir-distance-sensors

# Informative block - Start
p_ucontroler = "Pico _,W,2,2W"
p_HWdesc = "IR sensor distancia KY032 on GPIO16, 3,3 volt"
p_keyLib = "machine -> Pin & time.sleep"
p_project = "Basic HW test IR distance KY032 "
p_file = "Rbhwt_IRdist_1_0.py"
p_version = "1.0"
print(f"Project: {p_project} - Version: {p_version}")
print(f"Extra HW & connections : {p_HWdesc}")
print(f"Key library : {p_keyLib}")
print(f"Fichero del script : {p_file}")
print(f"Valid for Microcontroler: {p_ucontroler}")
# Informative block - End

from machine import Pin
from time import sleep

ir = Pin(16, Pin.IN, Pin.PULL_UP)   # digital IR sensor output
# some version of PICO 2 and PICO 2w have problems with pull_down,
# but not with pull_up

while True:
    if ir.value() == 0:    # obstacle detected (active LOW output)
        print("Obstacle detected!",end="\r") # write same line
    else:
        print("Clear             ", end="\r")
    sleep(0.1)
    

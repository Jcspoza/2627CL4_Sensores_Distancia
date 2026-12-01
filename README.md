# 2627CL4 Sensores para medir Distancia - <u>clase en borrador</u>

Indice evolutivo del las clases del taller + libros y webs de referencia:

[GitHub - Jcspoza/26_27Prog_RobotCMMBML_Index: Indice - Taller Programacion y Robotica 2026 - 2027 en CMM Benito Martin Lozano · GitHub](https://github.com/Jcspoza/26_27Prog_RobotCMMBML_Index)

### Tópicos que se van a cubrir en Sensores Distancia

1- Proyecto General del curso: radar con servo, sensor distancia y visualización tipo radar

2- Panorama de sensores de distancia básicos

- IR

- Ultrasonidos

- Laser ToF 

- otros 

3- Presentación y uso básico  sensor IR

4- Presentación y uso básico sensor ultrasonidos

5- Presentación y uso básico sensor Laser tipo ToF

6- ¿Cual elegir?

#### Materiales necesarios

| Material                                                                                                              | Descripcion                                | Kit SF | Montaje                                                                                                                                           |
| --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| uC PICO                                                                                                               |                                            | SI     |                                                                                                                                                   |
| Sensor IR                                                                                                             | modelo Ky-032                              | NO     | SIR#1                                                                                                                                             |
| [Sensor ultrasonidos](https://docs.sunfounder.com/projects/pico-2w-kit/en/latest/component/component_ultrasonic.html) | HCSR04 moderno alimentación a 3,3v posible | SI     | SUS#1 : Triger en GPIO12 + Echo en GPIO 13 / alimentación 3,3volt // **Compatible con display SH1106** que usa los GPIOS:4, 5, 16, 17, 18, 19, 20 |
| Sensor TOF                                                                                                            |                                            | NO     |                                                                                                                                                   |
| Cables dupond                                                                                                         |                                            | SI     |                                                                                                                                                   |
| Protoboard                                                                                                            |                                            | SI     |                                                                                                                                                   |

### Enlaces a tutoriales e información

| Tutorial                                                                                                                                                        | Nivel  | Notas                                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | ----------------------------------------------- |
| [3 tipos de sensores de distancia + programas básicos](https://dmccreary.github.io/learning-micropython/chapters/09-temp-distance-sensors/#ir-distance-sensors) | Básico | Mal diseño del programa para sensor ultrasonico |
| [sensor ultrasonidos completo](https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/)                                                |        | Maneja cambio de 5volt a 3.3 volt y excepciones |
|                                                                                                                                                                 |        |                                                 |

### Librerías y Programas importantes de la clase

| HW                                                         | Link LIBRERIA                                                                                     | Notas                                                                                                         |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| HC SR04 - Sensor distancia por ultrasonidos                | [Micropython driver for ultrasonic sensor HC-SR04](https://github.com/rsc1975/micropython-hcsr04) | Autor [Roberto Sanchez](https://github.com/rsc1975) / He hecho una versión mejorada con manejo de excepciones |
| HC SR04 - Sensor distancia por ultrasonidos - **MEJORADA** | [hcsr04m.py](hcsr04m.py)                                                                          | versión mejorada con manejo de excepciones: mala conexión y fuera de rango                                    |
|                                                            |                                                                                                   |                                                                                                               |

| Programa                                         | Montaje | Objetivo                                                                                        | Notas HW              |
| ------------------------------------------------ | ------- | ----------------------------------------------------------------------------------------------- | --------------------- |
| [Rbhwt_IRdist_1_0.py](Rbhwt_IRdist_1_0.py)       | SIR#1   |                                                                                                 | para el modelo KY-032 |
| [Rbhwt_HCSR04old_1_0.py](Rbhwt_HCSR04old_1_0.py) | SUS#1   | ANTIGUO NO USAR. Lectura de distancia básica sin usar: `machine.time_pulse_us()`                | modelo HCSR04         |
| [Rbhwt_HCSR04_3_0.py](Rbhwt_HCSR04_3_0.py)       | SUS#1   | Moderno usa: `machine.time_pulse_us()` + libreria modificada basada en la de de Roberto Sánchez |                       |

---

## 1. Proyecto General del curso: radar con servo, sensor distancia y visualización tipo radar

He hecho una web para ir acumulando los desarrollos hechos en cada clase, del proyecto general del curso. 

En la versión actual de esa web, del 2 de diciembre 2026, se muestran tutoriales en lso que basarse para aprender y opciones de configuración del proyecto.

[Proyecto General del curso 26 27 CMM BML: Radar en uPython · GitHub](https://github.com/Jcspoza/2627PG_Radar_uPython)

## 2. Panorama de sensores de distancia básicos

Una buena panorámica de sensores de distancia esta ya contada en una de las paginas de referencia que usamos normalmente para aprender micropython con la Pico

 [Micropython con Pico - Distance Sensors - Learning MicroPython](https://dmccreary.github.io/learning-micropython/chapters/09-temp-distance-sensors/#ir-distance-sensors)

o su pagina en github que es mas completa

[GitHub - dmccreary/learning-micropython · GitHub](https://github.com/dmccreary/learning-micropython)

En esa web se tratan los 3 sensores basicos:

* Sensor IR

* Sensor de ultrasonidos y

* Sensor ToF

Lee para tener una idea básica

## 3. Sensor IR

Es el mas básico. No esta en el Kit de SF y normalmente NO mide distancia, sino que reacciona a una distancia fijada.

yo he usado un modelo muy típico que es el **KY-032** que se puede comprar en [amazon ](https://www.amazon.es/Youmile-evitaci%C3%B3n-obst%C3%A1culos-infrarrojos-Electronics/dp/B09699DKWG/ref=pd_ci_mcx_mh_mcx_views_0_title?pd_rd_w=PyHhn&content-id=amzn1.sym.0a2094ea-ad73-42f7-866c-215dbe4d5b59%3Aamzn1.symc.30e3dbb4-8dd8-4bad-b7a1-a45bcdbc49b8&pf_rd_p=0a2094ea-ad73-42f7-866c-215dbe4d5b59&pf_rd_r=GT9NEAEB23TQSGNG9KB5&pd_rd_wg=yHzwH&pd_rd_r=f62a0f18-1e82-4c46-b93b-4af161eaca52&pd_rd_i=B09699DKWG) o aliexpres

IMPORTANTE : comprueba que el modulo que compres funcione a 3.3 volt

Programa de hw test

[Rbhwt_IRdist_1_0.py](Rbhwt_IRdist_1_0.py)

Analizar el programa es muy sencillo 

AVANZADO
Muchos sensores de obstáculos tipo **FC-51** o similares sí utilizan un **LM393** como comparador analógico.

En cambio, el KY-032 clásico suele usar:

- **NE555** para generar la portadora IR de 38 kHz, o 48khz ( en mi caso)
- Un receptor IR demodulador, parecido al de los mandos a distancia, que solo responde a 38khz o 48khz en mi caso

Por eso cuando ves el integrado de 8 patas en tu placa marcado como **NE555**, tienes la versión original del KY-032.

**¿Por qué modular a 38 kHz ( o 48Khz en mi caso?)**

Si el LED emitiera luz infrarroja continua:

- El sol.
- Las lámparas LED.
- Las bombillas halógenas.
- Otras fuentes IR.

generarían muchas falsas detecciones.

Al modular la señal a 38 kHz, o 48Khz, el receptor puede distinguir entre:

✅ luz IR procedente del propio emisor.

❌ luz ambiental.

Por eso el KY-032 suele ser mucho más inmune al ruido que otros sensores IR muy baratos.

## 4. Sensor Ultrasónico HC SR04

### 4.1 Intro al sensor

Aunque disponemos de [tutoriales de Sunfounder en el kit kepler para el HCSR04](https://docs.sunfounder.com/projects/pico-2w-kit/en/latest/component/component_ultrasonic.html) y en el [tutorial de los 3 sensores de distancia](https://dmccreary.github.io/learning-micropython/chapters/09-temp-distance-sensors/#ir-distance-sensors) antes indicado , el tutorial mas completo y con mejor manejo del sensor es este

[Sensor ultrasonidos completo](https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/)

IMPORTANTE: Los sensores modernos del tipo HCSR04 funciona tanto a 3,3 volt como a 5.0 volt, pero **si tenéis un sensor antiguo SOLO funcionara a 5volt**. Tiene un arreglo relativamente sencillo al tener que adaptar solo la señal de entrada a uC : [Ver el tutorial de profe tolocha](https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/)(https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/)

Como el sensor del kit kepler funciona a 3,3 volt, no complicaremos el montaje con adaptadores de entrada

Hay un **video bastante bueno sobre HCSR04**que dura solo 5 minutos y que merece la pena

[How Ultrasonic Sensor Works ? 3D Animated 🔥](https://youtu.be/iwD9RiqIHQw?si=9PWsr-YyhEEEDZZb)

El funcionamiento del sensor se puede resumir en 3 imágenes

1. ¿Qué son los ultrasonidos?
   ![](./doc/ultrasonic.png)

2. Funcionamiento del sensor de distancia ultrasonico HCSR04
   ![](./doc/ultrasonic_prin.webp)

3. Detalle de tiempos 
   ![](./doc/hcsr04_timing_trig_echo.webp)
   
   Manejo básico

### 4.2 Manejo básico (obsoleto)

En muchos tutoriales antiguos de manejo del HCSR04, no utilizan el método relativamente nuevo `machine.time_pulse_us()`que es más preciso que cualquier otro método que utilice Python puro. Incluyo un ejemplo aqui, por una cuestión mas que nada didáctica.

[Rbhwt_HCSR04old_1_0.py](Rbhwt_HCSR04old_1_0.py)

IMPORTANTE : **este programa NO maneja excepciones del tipo**:

* Mala conexión o no conexión ==> prueba a desconectar

* Objeto esta mas allá del rango del sensor ( unos 4,5 metros)

Precisión : según hoja de datos la precisión es de +/- 3mm

### 4.3 Manejo básico - Librería Roberto Sánchez Mejorada

Los tutoriales modernos como el de profe Tolocha usan la libreria de Roberto Sanchez

[GitHub - rsc1975/micropython-hcsr04: Micropython driver for ultrasonic sensor HC-SR04 · GitHub](https://github.com/rsc1975/micropython-hcsr04)

Que funciona bien y usa el nuevo comando de micropython `machine.time_pulse_us()`, pero que **en realidad no maneja correctamente los valores de error de este comando por time out**: -1 y -2

Ver documentación [machine — functions related to the hardware -> machine.time_pulse_us)](https://docs.micropython.org/en/latest/library/machine.html#machine.time_pulse_us)

He modificado ligeramente la libreria para que gestione errores de conexión y de fuera de rango

[hcsr04m.py](hcsr04m.py)

El programa de tes HW básico que usa esta libreria es 

[Rbhwt_HCSR04_3_0.py](Rbhwt_HCSR04_3_0.py)

### 4.4 Comprobación precisa de medida de distancia

Se puede usar un montaje simple como este :

![](./doc/hcsr04_mide40cm.jpg)

O hacer al go mas elaborado

Pendiente de hacer en la clase

---

Todo: 

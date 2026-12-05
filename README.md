TAREA 5 – PROYECTO EN GITHUB

Universidad Nacional Abierta ya Distancia – UNAD

Curso: Lenguajes Interpretados

Grupo: 202037696_32

Integrantes:
Juan Pablo Osso Saavedra , Klisman Jarney Parada Parada y Janier Eduardo Vesga Sierra

Descripción del proyecto

Este repositorio reúne los trabajos de programación desarrollados durante el curso Lenguajes Interpretados. El proyecto integra seis ejercicios realizados en Python, relacionados con la supervisión, consulta y procesamiento de información utilizada en diferentes escenarios de automatización industrial.

Los desarrollos están organizados en archivos y módulos independientes, de acuerdo con la función que cumple cada uno. Se incluyen ejercicios para simular el control de presión en una red de gas natural, consultar registros asociados a un caudalímetro mediante Modbus, procesar lecturas de temperatura de un sensor RTD PT100, simular el funcionamiento de un autoclave, consultar registros de un sensor BME680 y buscar valores de corriente que superan determinados límites.

Para facilitar el uso de estos desarrollos, se creó el archivo principal main.py, que presenta un menú desde el cual se puede seleccionar y ejecutar cada una de las funcionalidades. De esta manera, los ejercicios que inicialmente se encontraban separados quedaron reunidos en una misma aplicación.

Durante el desarrollo también se realizaron pruebas de funcionamiento en Google Colab y se compararon tiempos de ejecución en los ejercicios de optimización. En el procesamiento de temperaturas se obtuvo una reducción aproximada del 99,96 % del tiempo de ejecución, mientras que en la búsqueda de valores críticos de corriente se obtuvo una reducción aproximada del 84,26 %, de acuerdo con las mediciones realizadas.

Además, se revisó la presentación y organización del código mediante Pycodestyle, tomando como referencia las recomendaciones del estándar PEP 8. La revisión de los siete archivos Python no reportó errores de estilo.

GitHub se utilizó como espacio de almacenamiento e integración del proyecto, permitiendo organizar los archivos y consultar el historial de cambios registrados mediante commits. Así, el repositorio reúne los diferentes ejercicios del grupo y permite acceder de manera centralizada al programa principal y sus funcionalidades.

Ejecución del proyecto

Para utilizar el programa se debe abrir el archivo main.pyen un entorno compatible con Python 3 y ejecutarlo. Al iniciar, se muestra un menú con las opciones disponibles para seleccionar el ejercicio que se desea consultar.

# TAREA 5 – PROYECTO EN GITHUB

# Universidad Nacional Abierta y a Distancia – UNAD

Curso: Lenguajes Interpretados

Grupo: 202037696_32

# Integrantes:

Juan Pablo Osso Saavedra

Klisman Jarney Parada Parada

Janier Eduardo Vesga Sierra


# Descripción del proyecto

Este repositorio reúne los trabajos de programación desarrollados durante el curso Lenguajes Interpretados. El proyecto integra nueve módulos realizados en Python, relacionados con la supervisión, consulta y procesamiento de información en diferentes escenarios de automatización industrial.

Los desarrollos están organizados en archivos y módulos independientes. Entre ellos se encuentran ejercicios relacionados con el control de presión en una red de gas natural, la consulta de registros mediante Modbus, el procesamiento de lecturas de temperatura de un sensor RTD PT100, la simulación de un autoclave, la consulta de registros del sensor BME680, la búsqueda de valores críticos de corriente, el sistema de bombeo hidroneumático, la consulta de registros de un equipo Phocos y el procesamiento de alertas por sobretensión.
Para reunir las funcionalidades se creó el archivo principal main.py, que presenta un menú desde el cual se puede seleccionar y ejecutar cada uno de los nueve módulos. De esta manera, los ejercicios que inicialmente se encontraban separados quedaron integrados en una sola aplicación.

Durante el desarrollo se realizaron pruebas de funcionamiento en Google Colab y se compararon los tiempos de ejecución de dos ejercicios de optimización. En el procesamiento de temperaturas se obtuvo una reducción aproximada del 99,96 % del tiempo de ejecución, mientras que en la búsqueda de valores críticos de corriente se obtuvo una reducción aproximada del 84,26 %, de acuerdo con las mediciones realizadas.
También se revisó la organización y presentación del código mediante Pycodestyle, tomando como referencia las recomendaciones del estándar PEP 8. Esta revisión permitió comprobar aspectos como la indentación, los nombres de variables y funciones y la longitud de las líneas.
GitHub se utilizó como espacio de almacenamiento e integración del proyecto, permitiendo organizar los archivos, registrar los cambios mediante commits y consultar los aportes realizados por los integrantes. Así, el repositorio centraliza los nueve módulos y el programa principal.

# Ejecución del proyecto

Para utilizar el programa se debe abrir el archivo main.py en un entorno compatible con Python 3 y ejecutarlo. Al iniciar, se muestra un menú con las nueve opciones disponibles, desde el cual se puede seleccionar el módulo que se desea consultar. La última opción permite salir del programa.

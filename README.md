# TAREA 5 – PROYECTO EN GITHUB

Universidad Nacional Abierta y a Distancia – UNAD
Grupo: 202037696_32

# Integrantes

- Juan Pablo Osso Saavedra.
- Klisman Jarney Parada Parada.

# Descripción del proyecto

El proyecto consiste en la integración de seis soluciones de software desarrolladas en Python, orientadas a la supervisión y simulación de diferentes variables y procesos industriales.

El propósito es reunir los desarrollos realizados durante las actividades del curso en una aplicación modular, utilizando un programa principal (`main.py`) que permite acceder a las diferentes funcionalidades mediante un menú de selección.

# Escenarios integrados

1. Control de presión: simulación del monitoreo de una red de gas natural mediante el transductor XMLP010BC71F.
2. Consulta de registros Modbus: procesamiento de información asociada al caudalímetro TUF-2000M.
3. Optimización térmica: procesamiento de lecturas de temperatura de un sensor RTD PT100.
4. Control de temperatura: simulación de la lógica de funcionamiento de un autoclave.
5. Registros BME680: consulta de información almacenada en un diccionario de registros del sensor.
6. Búsqueda de corriente crítica: identificación de valores de corriente que superan los límites establecidos y generación de alertas.

# Tecnologías y herramientas

- Python 3.
- Git y GitHub.
- Google Colab.
- Pycodestyle.
- Estándar PEP 8.
- Biblioteca timeit para mediciones de rendimiento.

# Resultados de optimización

En el procesamiento térmico se evaluaron 10.000 lecturas, comparando una implementación original de complejidad O(N²) con una versión optimizada de complejidad O(N), basada en sumas acumuladas.

Se obtuvo una reducción aproximada del 99,96 % en el tiempo de ejecución, demostrando la importancia de utilizar algoritmos eficientes para el procesamiento de datos.

En la búsqueda de valores críticos de corriente también se obtuvo una mejora en el tiempo de ejecución, de acuerdo con las mediciones realizadas durante las actividades individuales.

# Estructura del repositorio

El proyecto contiene los archivos correspondientes a los diferentes escenarios, organizados mediante carpetas y módulos independientes. El archivo `main.py` centraliza el acceso a las funcionalidades integradas.

# Ejecución del proyecto

Para ejecutar la aplicación se debe abrir el archivo `main.py` en un entorno compatible con Python 3 y ejecutar el programa. Posteriormente, se presenta un menú que permite seleccionar el escenario que se desea consultar.

# Control de calidad

Se utilizó Pycodestyle para verificar el cumplimiento de las recomendaciones del estándar PEP 8 en los archivos Python del proyecto. La revisión realizada no reportó errores de estilo en los archivos evaluados.

# Control de versiones

GitHub se utilizó para almacenar el proyecto, organizar los archivos y registrar los cambios mediante commits, permitiendo realizar seguimiento a las contribuciones de los integrantes.



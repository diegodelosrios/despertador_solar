Este programa simula un despertador solar.

API usada (con su extensión json): https://api.sunrise-sunset.org/json/
***

·Módulos del programa: 

  'main.py'
  
  'motor_luz.py'
  
  'api_sol.py'
  ***

·Funcionalidad de 'api_sol.py':

Este módulo llama a la API para guardar la fecha y hora del amanecer del día siguiente.
***
·Funcionalidad de 'motor_luz.py':

  Este módulo calcula el progreso de la transición de tiempo entre la activación del despertador (brillo bajo) hasta su completación (brillo máximo) con 'def calcular_progreso()'.
  Esto permite calcular con precisión el color y brillo de los leds con 'def calcular_color_rgb()' (simulado como color en la terminal).
  Finalmente simula el despertador en la terminal con 'def simular_despertador()'.
  ***
·Funcionalidad de 'main.py':

  Crea la estructura ('class Exe()' ---> 'app') del programa interactivo ('def cuerpo()') para su efectiva simulación.
  Se le da la posibilidad al simulador de introducir la opción deseada ('modo sol real', 'modo hora concreta', 'continuar', 'salir del programa') ----> 'def configuracion_modos()'.

  -'modo sol real':
    Se pregunta los minutos de transición deseados, tomando la fecha del amanecer como fecha de activación del despertador.

  -'modo hora concreta':
    Se pregunta la hora y minuto de la completación de la transición del despertador, y la transición deseada.

  -'continuar':
    Ejecuta la simulación en la terminal, sin esperar al día siguiente. Es decir, en ese instante corre el tiempo de forma acelerada, y se ve en la terminal la cantidad de minutos que quedarían
    con su respectivo color.

  -'salir del programa': 
    Ejecuta 'break', como dice el nombre, sale del programa.

***
El programa se me ocurrió, y escribí en una hoja las ideas principales que requería, y, en resumen, una lluvia de ideas muy útiles (algunas), para el entendimiento del objetivo.

En el proceso de creación del programa he dispuesto de 'Google Gemini' con el fin de aprender gestión básica de APIs en la localidad de los módulos ejecutables de Python, y una resolución
eficaz de problemas y su entendimiento.

El proyecto me ha proporcionado un aprendizaje básico de la gestión de APIs, y gestión de tiempo en programas.

***
Requerimientos: en la terminal, ejecutar sin comillas 'pip install -r requirements.txt' y 'python main.py'.
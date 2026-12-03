import api_sol, motor_luz, datetime, time
from zoneinfo import ZoneInfo
import os

os.system("")

horarios = api_sol.obtener_horas_solares()

tiempo_deseado = datetime.datetime.now(ZoneInfo("Europe/Madrid")) + datetime.timedelta(
    minutes=30
)
reloj_simulado = datetime.datetime.now(ZoneInfo("Europe/Madrid")) + datetime.timedelta(
    minutes=0
)


while reloj_simulado <= tiempo_deseado:
    minutos_restantes = int((tiempo_deseado - reloj_simulado).total_seconds() // 60)

    progreso = motor_luz.calcular_progreso(tiempo_deseado, reloj_simulado)
    r, g, b = motor_luz.calcular_color_rgb(progreso)

    print(
        f"\033[38;2;{r};{g};{b}mFaltan {minutos_restantes} minutos para la alarma | RGB: ({r}, {g}, {b})\033[0m"
    )

    time.sleep(0.01)
    reloj_simulado += datetime.timedelta(seconds=1)

print("¡Fin del tiempo, empieza la alarma!")

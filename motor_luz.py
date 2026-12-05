import datetime, time, os

os.system("")


def calcular_color_rgb(progreso):
    if progreso < 0.5:
        r, g, b = 120 + progreso * 270, progreso * 220, 0

    else:
        p2 = (progreso - 0.5) * 2
        r, g, b = 255, 110 + p2 * 135, p2 * 60
    return int(r), int(g), int(b)


def calcular_progreso(momento_alarma, tiempo_transicion, tiempo_ahora):
    tiempo_transicion = datetime.timedelta(minutes=tiempo_transicion)
    inicio_despertador = momento_alarma - tiempo_transicion

    segundo = (tiempo_ahora - inicio_despertador).total_seconds()
    segundo_total = tiempo_transicion.total_seconds()
    progreso = max(0.0, min(1.0, segundo / segundo_total))

    return progreso


def simular_despertador(momento_alarma, tiempo_transicion):
    tiempo_ahora = momento_alarma - datetime.timedelta(minutes=tiempo_transicion)

    while tiempo_ahora <= momento_alarma:
        minutos_restantes = int((momento_alarma - tiempo_ahora).total_seconds() // 60)
        progreso = calcular_progreso(momento_alarma, tiempo_transicion, tiempo_ahora)
        r, g, b = calcular_color_rgb(progreso)

        print(
            f"\033[38;2;{r};{g};{b}mFaltan {minutos_restantes} minutos para la alarma | RGB: ({r}, {g}, {b})\033[0m"
        )

        time.sleep(0.1)
        tiempo_ahora += datetime.timedelta(minutes=1)

    print("¡Fin del tiempo, empieza la alarma!")

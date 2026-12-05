import datetime, time, os

os.system("")


def calcular_color_rgb(progreso):
    if progreso < 0.5:
        r, g, b = 120 + progreso * 270, progreso * 220, 0

    else:
        p2 = (progreso - 0.5) * 2
        r, g, b = 255, 110 + p2 * 135, p2 * 60
    return int(r), int(g), int(b)


def calcular_progreso(m_alarma, t_trans, t_ahora):
    td_trans = datetime.timedelta(minutes=t_trans)
    ini = m_alarma - td_trans

    seg = (t_ahora - ini).total_seconds()
    seg_total = td_trans.total_seconds()
    progreso = max(0.0, min(1.0, seg / seg_total))

    return progreso


def simular_despertador(m_alarma, t_trans):
    # Arrancamos la simulación justo cuando empieza el amanecer artificial
    t_ahora = m_alarma - datetime.timedelta(minutes=t_trans)

    while t_ahora <= m_alarma:
        minutos_restantes = int((m_alarma - t_ahora).total_seconds() // 60)
        progreso = calcular_progreso(m_alarma, t_trans, t_ahora)
        r, g, b = calcular_color_rgb(progreso)

        print(
            f"\033[38;2;{r};{g};{b}mFaltan {minutos_restantes} minutos para la alarma | RGB: ({r}, {g}, {b})\033[0m"
        )

        time.sleep(0.05)
        t_ahora += datetime.timedelta(minutes=1)

    print("¡Fin del tiempo, empieza la alarma!")

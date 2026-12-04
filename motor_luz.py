import datetime, time, os
from zoneinfo import ZoneInfo

os.system("")


def calcular_progreso(m_alarma, t_trans):
    t_trans = datetime.timedelta(minutes=t_trans)
    ini = m_alarma - t_trans

    s_actual = datetime.datetime.now(ZoneInfo("Europe/Madrid"))
    seg = (s_actual - ini).total_seconds()
    seg_total = t_trans * 60
    progreso = max(0.0, min(1.0, seg / seg_total))

    return progreso


def calcular_color_rgb(progreso):
    if progreso < 0.5:
        r, g, b = 120 + progreso * 270, progreso * 220, 0

    else:
        p2 = (progreso - 0.5) * 2
        r, g, b = 255, 110 + p2 * 135, p2 * 60
    return int(r), int(g), int(b)


def simular_despertador(m_alarma, t_trans, t_ahora=None):
    if t_ahora is None:
        t_ahora = datetime.datetime.now(ZoneInfo("Europe/Madrid"))

    while 0 != datetime.timedelta(m_alarma, t_ahora):
        minutos_restantes = m_alarma - t_trans
        progreso = calcular_progreso(m_alarma, t_trans)
        r, g, b = calcular_color_rgb(progreso)

        print(
            f"\033[38;2;{r};{g};{b}mFaltan {minutos_restantes} minutos para la alarma | RGB: ({r}, {g}, {b})\033[0m"
        )

        time.sleep(0.01)
        t_ahora += datetime.timedelta(seconds=1)

    print("¡Fin del tiempo, empieza la alarma!")

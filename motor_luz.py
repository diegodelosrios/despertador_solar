import datetime


def calcular_progreso(hora_objetivo, hora_actual, minutos_trans=30):
    transicion = datetime.timedelta(minutes=minutos_trans)
    inicio_despertador = hora_objetivo - transicion

    seg_actual = hora_actual
    seg = (seg_actual - inicio_despertador).total_seconds()
    seg_total = minutos_trans * 60
    progreso = max(0.0, min(1.0, seg / seg_total))

    return progreso


def calcular_color_rgb(progreso):
    if progreso < 0.5:
        r, g, b = 120 + progreso * 270, progreso * 220, 0

    else:
        p2 = (progreso - 0.5) * 2
        r, g, b = 255, 110 + p2 * 135, p2 * 60
    return int(r), int(g), int(b)

import datetime
from zoneinfo import ZoneInfo
import api_sol, motor_luz


class SimuladorDespertadorSolar:

    def __init__(self):
        self.amanecer = api_sol.obtener_horas_solares()
        self.momento_alarma = self.amanecer
        self.tiempo_transicion = 30
        self.mostrar_modos = [
            "1 · Sol real",
            "2 · Hora concreta",
            "3 · Continuar",
            "4 · Salir de la simulación",
        ]

    def definicion_transicion(self):
        while True:
            try:
                valor = int(
                    input(
                        "Determina los minutos de transición solar antes de la alarma (5-60): "
                    )
                )
                if valor in range(5, 61):
                    self.tiempo_transicion = valor
                    break
                print("Determina correctamente los minutos de transición...")
            except ValueError:
                print("Determina correctamente los minutos de transición...")

    def configuracion_modos(self):
        while True:
            print("-------------Modos-------------")
            for modo in self.mostrar_modos:
                print(modo)
            print("- - - - - - - - - - - - - - - -")

            try:
                modo = int(input("Elección (número): "))
            except ValueError:
                print("Determina correctamente el modo...")
                continue

            if modo == 1:
                self.momento_alarma = self.amanecer
                print(
                    f"Hora del amanecer completo: {self.momento_alarma.strftime('%H:%M')}"
                )
                self.definicion_transicion()

            elif modo == 2:
                try:
                    hora_amanecer = int(input("Hora (0-23): "))
                    minuto_amanecer = int(input("Minuto (0-59): "))
                    if hora_amanecer not in range(
                        0, 24
                    ) or minuto_amanecer not in range(0, 60):
                        print("Introduce correctamente la hora o minuto...")

                    else:
                        manana = datetime.datetime.now(ZoneInfo("Europe/Madrid"))
                        self.momento_alarma = manana.replace(
                            hour=hora_amanecer, minute=minuto_amanecer
                        )
                        self.definicion_transicion()

                except ValueError:
                    print("Introduce correctamente la hora o minuto...")

            elif modo == 3:
                motor_luz.simular_despertador(
                    self.momento_alarma, self.tiempo_transicion
                )

            elif modo == 4:
                print("-------------------------------")
                print("Cerrando programa...")
                print("-------------------------------")
                break

            else:
                print("Determina correctamente el modo...")

    def cuerpo(self):
        print("-------------------------------")
        print("Simulacion de despertador solar")
        self.configuracion_modos()


app = SimuladorDespertadorSolar()
app.cuerpo()

import api_sol, motor_luz, os, datetime

# Cuerpo del programa interactivo (selección de modos, configuración).
# Para no complicar más, suponemos que la hora en la que
# se configura el despertador es la del día siguiente.


class exe:
    def __init__(self):
        self.amanecer = api_sol.obtener_horas_solares()
        self.hora_amanecer = datetime.datetime.time(self.amanecer)
        self.momento_alarma = datetime.datetime.time(self.amanecer)
        self.tiempo_transicion = 0
        self.mostrar_modos = [
            "1 · Sol real",
            "2 · Hora concreta",
            "3 · Continuar",
            "4 · Salir de la simulación",
        ]

    def definicion_transicion(self):
        repetir_transicion = True
        while repetir_transicion:
            try:
                tiempo_transicion = int(
                    input(
                        "Determina los minutos de transición solar antes de la alarma (5-60): "
                    )
                )

                if tiempo_transicion not in range(5, 61):
                    print("Determina correctamente los minutos de transición...")

                else:
                    break

            except ValueError:
                print("Determina correctamente los minutos de transición...")

    def configuracion_modos(self):
        repetir_modos = True

        while repetir_modos:
            try:
                print("-------------Modos-------------")
                for modo in self.mostrar_modos:
                    print(modo)
                print("- - - - - - - - - - - - - - - -")
                modo = int(input("Elección (número): "))

                if modo == 1:
                    print(f"Hora del amanecer completo: {self.hora_amanecer}")
                    self.definicion_transicion()

                elif modo == 2:
                    hora_alarma = int(input("Hora de la alarma (0-23): "))
                    minuto_alarma = int(input("Minuto de la alarma (0-59): "))
                    self.momento_alarma = datetime.datetime.time(
                        hora_alarma, minuto_alarma
                    )
                    self.definicion_transicion()

                elif modo == 3:
                    motor_luz.simular_despertador(
                        self.momento_alarma, self.tiempo_transicion
                    )

                elif modo == 4:
                    print("-------------------------------")
                    print("Cerrando programa...")
                    print("-------------------------------")
                    os._exit(True)

                else:
                    print("Determina correctamente el modo...")

            except ValueError:
                print("Determina correctamente el modo...")

    def cuerpo(self):
        encendido = True
        while encendido:
            print("-------------------------------")
            print("Simulacion de despertador solar")
            self.configuracion_modos()


Exe = exe()
Exe.cuerpo()

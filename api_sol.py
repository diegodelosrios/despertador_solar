import datetime, requests
from zoneinfo import ZoneInfo


def obtener_horas_solares(lat=40.4168, lng=-3.7038, zona="Europe/Madrid"):
    url = f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lng}&date=tomorrow&formatted=0"
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        datos = respuesta.json()
        amanecer = datos.get("results").get("sunrise")
        amanecer_dt = datetime.datetime.fromisoformat(amanecer).astimezone(
            ZoneInfo(zona)
        )
        return amanecer_dt
    return None

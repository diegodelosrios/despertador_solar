import datetime, requests
from zoneinfo import ZoneInfo


def obtener_horas_solares(lat=40.4168, lng=-3.7038, zona="Europe/Madrid"):
    url = f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lng}&formatted=0"
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        datos = respuesta.json()

        amanecer = datos.get("results").get("sunrise")
        atardecer = datos.get("results").get("sunset")

        amanecer_dt = datetime.datetime.fromisoformat(amanecer)
        amanecer_dt = amanecer_dt.astimezone(ZoneInfo(zona))
        atardecer_dt = datetime.datetime.fromisoformat(atardecer)
        atardecer_dt = atardecer_dt.astimezone(ZoneInfo(zona))

        return {"amanecer": amanecer_dt, "atardecer": atardecer_dt}

    else:
        return None

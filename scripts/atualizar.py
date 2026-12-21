#!/usr/bin/env python3
"""Baixa maré, correntes e vento da Open-Meteo e grava data/atual.json.

Fontes (via Open-Meteo, uso não comercial):
- Maré e correntes: MeteoFrance SMOC / Copernicus Marine (0,08°)
- Vento a 10 m: modelos globais da Open-Meteo (best match)

Uso:  python scripts/atualizar.py            -> dados reais
      python scripts/atualizar.py --exemplo  -> dados sintéticos (sem internet)
"""
import json, math, sys, urllib.request, urllib.parse, datetime as dt, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "atual.json"
TZ = "America/Bahia"

# ponto de maré: em frente à barra de Cabedelo (estuário do Rio Paraíba)
MARE = (-6.97, -34.80)
# correntes: faixa costeira de João Pessoa à Baía da Traição
CORRENTE = [(-7.18, -34.76), (-7.10, -34.77), (-7.02, -34.77), (-6.94, -34.78),
            (-6.86, -34.82), (-6.78, -34.86), (-6.70, -34.88), (-6.64, -34.90),
            (-7.12, -34.66), (-6.96, -34.67), (-6.80, -34.72), (-6.66, -34.76)]
# vento
VENTO = [(-7.12, -34.86), (-6.98, -34.84), (-6.90, -34.89), (-6.69, -34.94), (-6.95, -34.68)]

def get(url, params):
    q = urllib.parse.urlencode(params, safe=",")
    with urllib.request.urlopen(f"{url}?{q}", timeout=60) as r:
        d = json.load(r)
    return d if isinstance(d, list) else [d]

def to_ms(v, unit):
    if v is None: return None
    u = (unit or "").lower()
    if "km" in u: return v / 3.6
    if "kn" in u: return v * 0.514444
    if "mp" in u: return v * 0.44704
    return v

def vec(speed, direction_to):  # direção PARA onde flui (0 = norte) -> (u leste, v norte)
    if speed is None or direction_to is None: return (None, None)
    a = math.radians(direction_to)
    return (round(speed * math.sin(a), 3), round(speed * math.cos(a), 3))

def real():
    common = {"timezone": TZ, "past_days": 1, "forecast_days": 3}
    pts = [MARE] + CORRENTE
    m = get("https://marine-api.open-meteo.com/v1/marine", {
        **common, "latitude": ",".join(str(p[0]) for p in pts), "longitude": ",".join(str(p[1]) for p in pts),
        "hourly": "sea_level_height_msl,ocean_current_velocity,ocean_current_direction,wave_height,wave_direction",
        "cell_selection": "sea"})
    w = get("https://api.open-meteo.com/v1/forecast", {
        **common, "latitude": ",".join(str(p[0]) for p in VENTO), "longitude": ",".join(str(p[1]) for p in VENTO),
        "hourly": "wind_speed_10m,wind_direction_10m", "wind_speed_unit": "ms"})
    times = m[0]["hourly"]["time"]
    tide = m[0]["hourly"]["sea_level_height_msl"]
    wave = {"h": m[0]["hourly"].get("wave_height"), "dir": m[0]["hourly"].get("wave_direction")}
    cur = []
    for (lat, lon), d in zip(pts[1:], m[1:]):
        unit = d.get("hourly_units", {}).get("ocean_current_velocity")
        uv = [vec(to_ms(s, unit), a) for s, a in zip(d["hourly"]["ocean_current_velocity"], d["hourly"]["ocean_current_direction"])]
        cur.append({"lat": lat, "lon": lon, "u": [a for a, _ in uv], "v": [b for _, b in uv]})
    wind = []
    for (lat, lon), d in zip(VENTO, w):
        # direção meteorológica = DE onde vem -> soma 180° para obter para onde vai
        uv = [vec(s, None if a is None else (a + 180) % 360) for s, a in zip(d["hourly"]["wind_speed_10m"], d["hourly"]["wind_direction_10m"])]
        wt = d["hourly"]["time"]
        if wt != times:  # alinha pelo horário
            idx = {t: i for i, t in enumerate(wt)}
            uv = [uv[idx[t]] if t in idx else (None, None) for t in times]
        wind.append({"lat": lat, "lon": lon, "u": [a for a, _ in uv], "v": [b for _, b in uv]})
    return {"exemplo": False, "times": times, "tide": tide, "wave": wave, "current": cur, "wind": wind}

def exemplo():
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).replace(minute=0, second=0, microsecond=0)
    t0 = now - dt.timedelta(hours=24)
    times = [(t0 + dt.timedelta(hours=k)).strftime("%Y-%m-%dT%H:%M") for k in range(96)]
    hrs = [k for k in range(96)]
    tide = [round(0.95 * math.cos(2 * math.pi * (h - 3) / 12.42) + 0.25 * math.cos(2 * math.pi * (h - 5) / 12.0), 3) for h in hrs]
    cur = []
    for lat, lon in CORRENTE:
        u, v = [], []
        for h in hrs:
            s = 0.28 + 0.08 * math.sin(2 * math.pi * h / 12.42 + lon)
            a = math.radians(345 + 10 * math.sin(2 * math.pi * h / 24))
            u.append(round(s * math.sin(a), 3)); v.append(round(s * math.cos(a), 3))
        cur.append({"lat": lat, "lon": lon, "u": u, "v": v})
    wind = []
    for lat, lon in VENTO:
        u, v = [], []
        for k, t in enumerate(times):
            hr = int(t[11:13])
            s = 5.5 + 2.5 * math.sin(2 * math.pi * (hr - 9) / 24)
            frm = 110 + 15 * math.sin(2 * math.pi * k / 40)
            a = math.radians(frm + 180)
            u.append(round(s * math.sin(a), 2)); v.append(round(s * math.cos(a), 2))
        wind.append({"lat": lat, "lon": lon, "u": u, "v": v})
    wave = {"h": [round(1.3 + 0.3 * math.sin(h / 9), 2) for h in hrs], "dir": [110 for _ in hrs]}
    return {"exemplo": True, "times": times, "tide": tide, "wave": wave, "current": cur, "wind": wind}

if __name__ == "__main__":
    data = exemplo() if "--exemplo" in sys.argv else real()
    data["gerado_em"] = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).strftime("%Y-%m-%dT%H:%M")
    data["fuso"] = TZ
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    print("ok", OUT, len(data["times"]), "horas", "(exemplo)" if data["exemplo"] else "")

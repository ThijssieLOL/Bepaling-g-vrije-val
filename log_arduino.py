"""Lees valtijden van de Arduino (freefall.ino) en sla ze op.

Gebruik (sluit eerst de seriele monitor van de Arduino IDE!):
    python log_arduino.py --port COM3 --h 0.500 --n 10

- Schrijft elke meting naar metingen.csv (h_m, t_us, tijdstip).
- Print aan het eind een regel die je direct in de notebook-dict `metingen` kunt plakken.
- COM-poort vinden: python log_arduino.py --list
"""
import argparse, csv, datetime, os, statistics
import serial
from serial.tools import list_ports

ap = argparse.ArgumentParser()
ap.add_argument("--port", help="bijv. COM3")
ap.add_argument("--h", type=float, help="afstand tussen de lichtstralen in m")
ap.add_argument("--n", type=int, default=10, help="aantal vallen")
ap.add_argument("--bestand", default="metingen.csv")
ap.add_argument("--list", action="store_true", help="toon beschikbare COM-poorten")
a = ap.parse_args()

if a.list or not a.port:
    for p in list_ports.comports():
        print(p.device, "-", p.description)
    raise SystemExit

if a.h is None:
    raise SystemExit("Geef --h (afstand in m)")

nieuw = not os.path.exists(a.bestand)
tijden = []
with serial.Serial(a.port, 9600, timeout=None) as ser, open(a.bestand, "a", newline="") as f:
    w = csv.writer(f)
    if nieuw:
        w.writerow(["h_m", "t_us", "tijdstip"])
    ser.reset_input_buffer()
    print(f"h = {a.h} m: laat de kogel {a.n}x vallen ...")
    while len(tijden) < a.n:
        regel = ser.readline().decode(errors="ignore").strip()
        if not regel.isdigit():
            continue
        t = int(regel)
        if t > 2_000_000:   # > 2 s: waarschijnlijk sluizen omgewisseld of twee vallen gemeten
            print(f"  {t} us genegeerd (> 2 s): controleer of de BOVENSTE sluis op pin 8 zit")
            continue
        tijden.append(t)
        w.writerow([a.h, t, datetime.datetime.now().isoformat(timespec="seconds")])
        f.flush()
        print(f"  {len(tijden):2d}: {t} us")

if len(tijden) > 1:
    print(f"gemiddeld {statistics.mean(tijden):.0f} us, s = {statistics.stdev(tijden):.0f} us")
print("\nPlak in de notebook:")
print(f"    {a.h}: np.array([{', '.join(map(str, tijden))}]),")

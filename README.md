# Bepaling van g met de vrije val

Practicum: g bepalen binnen 0,5 % van 9,812 m/s² met een vallende kogel en twee lichtsluizen op een Arduino.

| Bestand | Wat |
|---|---|
| [voorbereiding_vrije_val.md](voorbereiding_vrije_val.md) | Checklist, theorie en aannames, foutenbegroting, meetplan |
| [G_val_ingevuld.ipynb](G_val_ingevuld.ipynb) | Labjournaal met stopwatch-analyse, verwerking (fit) en strijdigheidsanalyse |
| [freefall/freefall.ino](freefall/freefall.ino) | Arduino-code van de cursus (9600 baud) |
| [log_arduino.py](log_arduino.py) | Logt Arduino-tijden naar `metingen.csv` |

**Let op:** START = **pin 2**, STOP = **pin 4**, voeding = **pin 8** (`freefall.ino`, versie van Boris). Meetdata vul je in de cel onder *Execution* in: de vaste afstanden (groen, rood, geel) en de tabel `metingen` met een rij `[H_balk, t]` per val.

```
python log_arduino.py --list
python log_arduino.py --port COM3 --h 1.250 --n 10
```

# Bepaling van g met de vrije val

Practicum: g bepalen binnen 0,5 % van 9,812 m/s² met een vallende kogel en twee lichtsluizen op een Arduino.

| Bestand | Wat |
|---|---|
| [voorbereiding_vrije_val.md](voorbereiding_vrije_val.md) | Checklist, theorie en aannames, foutenbegroting, meetplan |
| [G_val_ingevuld.ipynb](G_val_ingevuld.ipynb) | Labjournaal met stopwatch-analyse, verwerking (fit) en strijdigheidsanalyse |
| [freefall/freefall.ino](freefall/freefall.ino) | Arduino-code van de cursus (9600 baud) |
| [log_arduino.py](log_arduino.py) | Logt Arduino-tijden naar `metingen.csv` |

**Let op:** de bovenste sluis moet op **pin 8**. De notebook bevat testdata (`GEBRUIK_TESTDATA = True`): zet die uit voordat je inlevert.

```
python log_arduino.py --list
python log_arduino.py --port COM3 --h 0.500 --n 10
```

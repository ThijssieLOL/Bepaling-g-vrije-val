# Voorbereiding: bepaling van g met de vrije val

> Dit is een **concept**. Controleer de getallen tegen de echte opstelling (soort sensoren, kogel, statief) en pas aan waar nodig. De assistent keurt het meetplan goed, dus zorg dat je elke keuze zelf kunt uitleggen.

Doel: g bepalen binnen 0,5 % van 9,812 m/s², dus met een fout van hoogstens **±0,049 m/s²**. Voor een zinnig vierde significant cijfer (9,81**x**) mik je eigenlijk op ±0,01 m/s², ofwel ongeveer 0,1 %.

---

## 1. Checklist vooraf

- [x] Arduino IDE geïnstalleerd
- [x] `freefall/freefall.ino` staat klaar. Download liever de officiële versie van de cursussite als dat lukt.
- [x] Python-pakketten aanwezig: numpy, scipy, matplotlib en pyserial
- [ ] Labjournaal gedownload (staat op de cursussite)
- [ ] Testmeting met stopwatch: 5× vallen van 1,0 m, en daarna 10× (zie §3)
- [ ] Arduino-test: een paar keer laten vallen om de spreiding te zien (zie §4)
- [ ] Meetplan (§6) ingevuld in het labjournaal en **goedgekeurd door de assistent**

Arduino aansluiten: kies **Tools → Port** de juiste COM-poort, klik op de upload-pijl en open de **seriële monitor op 9600 baud**. Sluit de seriële monitor voordat je `log_arduino.py` gebruikt, want de poort kan maar door één programma tegelijk gebruikt worden.

---

## 2. Theorie: wat ontbreekt er aan de simpele formule

De simpele theorie zegt: een voorwerp valt vanuit rust over een hoogte h, dus

$$h = \tfrac12 g t^2 \quad\Rightarrow\quad g = \frac{2h}{t^2}$$

Die formule rust op een aantal aannames. Elke aanname moet je benoemen en zo nodig controleren:

| Aanname | Klopt het? | Wat doe je eraan |
|---|---|---|
| **Beginsnelheid bij de START-sensor is 0** | Nee. De kogel heeft al een stukje gevallen voordat hij de eerste sensor raakt, dus hij heeft daar al een snelheid $v_0$. | Gebruik $h = v_0 t + \tfrac12 g t^2$. Meet bij **meerdere afstanden h** tussen de sensoren, laat de kogel steeds vanaf **hetzelfde loslaatpunt** vallen en fit met $v_0$ en $g$ als vrije parameters. |
| **Geen luchtweerstand** | Bij benadering. Voor een stalen kogel van 2 cm over ongeveer 1 m geeft luchtweerstand een fout van ongeveer 0,1 % in g (zie hieronder). Een houten of plastic bal geeft rond de 1 %. | Gebruik een kleine kogel met hoge dichtheid (staal). Valideer door twee verschillende kogels te vergelijken, of door te kijken of de residuen een trend tonen. |
| **h is de afstand tussen de sensoren** | Alleen als beide sensoren triggeren op hetzelfde punt van de kogel, namelijk de onderkant. | Meet h tussen de **lichtstralen** (hart op hart), niet tussen de behuizingen. Zorg dat de kogel recht door het midden van beide stralen valt; een schietlood helpt daarbij. |
| **De sensoren reageren direct** | Elke sensor heeft een kleine vertraging. | Bij twee gelijke sensoren valt die vertraging weg tegen elkaar. `micros()` heeft een resolutie van 4 µs; dat is verwaarloosbaar. |
| **Verticale val** | Een scheef statief maakt de werkelijke valweg langer. | Zet het statief recht met een waterpas of schietlood. Bij 1° scheefstand is de fout 0,015 %, dus verwaarloosbaar mits je het controleert. |
| **g is constant** | Ja. Over 1 m verandert g maar ongeveer 3·10⁻⁵ %. | Niets. |

### Luchtweerstand (afschatting)

$F_w = \tfrac12 \rho_{lucht} C_d A v^2$. Schrijf $a = g - k v^2$ met $k = \rho_{lucht} C_d A/(2m)$. Dan wordt de gemeten g ongeveer $g_{eff} \approx g\,(1 - k h/3)$.

- Stalen kogel, d = 2 cm: m = 33 g, A = 3,1·10⁻⁴ m², C_d ≈ 0,47. Dat geeft k ≈ 2,7·10⁻³ m⁻¹, dus bij h = 1 m een fout van **≈ 0,09 %**. Dat is klein, maar niet nul ten opzichte van de 0,1 % waar je op mikt.
- k schaalt met $1/(\rho_{kogel}\, d)$. Een houten bal is dus ongeveer 10× slechter.

### Linearisering (handig voor de grafiek)

Deel $h = v_0 t + \tfrac12 g t^2$ door t:

$$\frac{h}{t} = v_0 + \tfrac12 g\, t$$

Zet je **h/t tegen t** uit, dan krijg je een rechte lijn met richtingscoëfficiënt **g/2** en snijpunt **v₀**. Met dit plaatje kun je ook direct zien of de theorie klopt: is het echt een rechte lijn?

---

## 3. Testmeting met stopwatch (voorbereidingsstap 3 t/m 7)

Reken alles uit met `python stopwatch.py`. Daarin vul je je tijden in.

**Foutpropagatie**, uitgaande van vallen vanuit rust over h:

$$\frac{\delta g}{g} = \sqrt{\left(\frac{\delta h}{h}\right)^2 + \left(2\frac{\delta t}{t}\right)^2}$$

Bij h = 1,000 m is t ≈ 0,4515 s. Voor δg/g ≤ 0,5 % met δh = 1 mm (0,1 %) moet gelden **δt ≤ 1,1 ms**.

- Een stopwatch heeft een reactietijdspreiding van ongeveer 0,05 tot 0,2 s. Dat is **50 tot 200 keer te groot**. De stopwatch is dus ruim onvoldoende; die conclusie moet je laten zien bij stap 7.
- **"10 valtijden" werkt anders dan bij de slinger.** Bij de slinger meet je 10 periodes in één meting: de fout van het indrukken blijft gelijk, en gedeeld door 10 wordt hij 10× kleiner. Een val kun je niet zo opstapelen. Je kunt alleen 10 losse vallen middelen, en dan krijg je een standaardfout $s/\sqrt{10}$, dus een verbetering van maar ≈3,2×. Bovendien neemt middelen een **systematische** fout niet weg. Reactietijd is zo'n fout: je drukt bijvoorbeeld steeds te laat bij het starten.
- Conclusie: ook met 10 metingen is de stopwatch ruim onvoldoende. Daarom de Arduino.

---

## 4. Arduino-test (voorbereidingsstap 8)

Laat de kogel 10 tot 20 keer vallen bij één vaste afstand en bekijk de spreiding (`log_arduino.py` met `--n 20`).

Verwachting: de spreiding komt nu niet meer van de timer (µs), maar van **hoe je loslaat**. Als het loslaatpunt varieert, varieert v₀ en dus t. Een spreiding van ≲ 0,5 ms bij één h is goed. Is die veel groter, verbeter dan eerst het loslaten (zie §5).

---

## 5. Keuzes om de onzekerheid te verkleinen

| Keuze | Onderbouwing |
|---|---|
| **Meerdere h-waarden (≥ 6), van ≈ 0,20 tot ≈ 1,0 m** | Nodig om v₀ en g los van elkaar te fitten. Een groot bereik in t geeft een nauwkeurigere helling. Het bereik hangt af van het statief. |
| **≥ 10 vallen per h** | Middelen reduceert de toevallige fout met √N. Uit de Arduino-test (§4) volgt hoeveel er echt nodig is. |
| **Vast loslaatpunt** (klem, elektromagneet of vinger tegen een aanslag) | v₀ moet bij alle metingen gelijk zijn, anders klopt het model niet. Houd het loslaatpunt dicht boven de START-sensor (een paar cm), dan is v₀ klein. |
| **Bovenste sensor vast, onderste sensor verschuiven** | Zo blijft v₀ bij elke h hetzelfde. |
| **h meten met een meetlat, op 1 mm nauwkeurig**, hart op hart tussen de stralen | δh/h = 0,1 % bij 1 m. Grotere h geeft een relatief kleinere fout. |
| **Stalen kogel** | Luchtweerstand ≲ 0,1 % (zie §2). |
| **Volgorde van h-waarden door elkaar** (bijv. 0,5 – 0,2 – 0,9 – …) | Zo vallen langzame drift en vermoeidheid niet samen met h. |

---

## 6. Meetplan (in te vullen in het labjournaal)

**Opstelling:** statief met twee lichtsluizen (START op pin 8, STOP op pin 2), een stalen kogel, een meetlat, een loslaatmechanisme en een vangbak met doek of zand.

**Grootheden en meetinstrumenten**

| Grootheid | Instrument | Onzekerheid (schatting, valideren!) |
|---|---|---|
| t (tijd tussen sensoren) | Arduino `micros()` | resolutie 4 µs; spreiding uit metingen bepalen |
| h (afstand tussen stralen) | meetlat / rolmaat | ± 1 mm |
| d en m van de kogel | schuifmaat, weegschaal | alleen voor de luchtweerstandsschatting |

**Meetschema**

| # | h (m) | aantal vallen |
|---|---|---|
| 1 | 0,20 | 10 |
| 2 | 0,35 | 10 |
| 3 | 0,50 | 10 |
| 4 | 0,65 | 10 |
| 5 | 0,80 | 10 |
| 6 | 0,95 | 10 |

(Voer ze uit in een door elkaar gehusselde volgorde.)

**Procedure**

1. Statief recht zetten (schietlood). Bovenste sensor vastzetten, loslaatpunt een paar cm erboven.
2. Code uploaden, seriële monitor sluiten.
3. Onderste sensor op de gekozen h zetten en h meten tussen de stralen.
4. `python log_arduino.py --port COMx --h <h> --uh 0.001 --n 10`
5. Herhaal voor alle h. Alles komt in `metingen.csv`.
6. Optionele validatie: herhaal één h met een andere kogel (luchtweerstand), of kijk hoe groot de spreiding wordt bij een slordig loslaatpunt.

**Verwerking** (`python verwerking.py metingen.csv`)

- Per h: het gemiddelde t, de standaarddeviatie s en de standaardfout $s/\sqrt N$.
- Een gewogen fit van $h = v_0 t + \tfrac12 g t^2$ met de effectieve-variantiemethode, zodat de onzekerheid in zowel h als t meetelt: $\sigma_{eff}^2 = \delta h^2 + (v\,\delta t)^2$ met $v = v_0 + g t$.
- Uitvoer: g ± u_g, v₀, χ²_red, een grafiek met residuen en de gelineariseerde grafiek h/t tegen t.
- **Strijdigheidsanalyse:** $|g_{meting} - g_{Delft}| \le 2\sqrt{u_g^2 + u_{ref}^2}$ betekent "niet strijdig".
- Controle van het model: zijn de residuen willekeurig verdeeld? Is χ²_red ≈ 1? Is v₀ consistent met de hoogte van het loslaatpunt? Er geldt $v_0 = \sqrt{2 g s_0}$.

**Haalbaarheid (afschatting met de fit):** v₀ en g worden samen gefit en zijn sterk gecorreleerd. Daardoor telt **δh het zwaarst**. De tijd telt nauwelijks mee.

| Meetplan | u_g (m/s²) |
|---|---|
| 6 hoogtes 0,2–0,95 m, δh = 1 mm, s₀ = 3 cm | 0,052 (**te groot**: 0,5 %) |
| idem, δh = 0,5 mm | 0,032 |
| 10 hoogtes, δh = 0,5 mm | 0,026 |
| 10 hoogtes, δh = 0,5 mm, s₀ = 0,5 cm | 0,022 |
| 6 hoogtes 0,1–1,5 m, δh = 0,5 mm, s₀ = 0,5 cm | 0,017 |

**Keuze:** 10 hoogtes over het grootst mogelijke bereik. Lees h drie keer af, zodat δh ≈ 0,5 mm. Houd het loslaatpunt dicht boven de bovenste sluis.

> **Pas het meetschema hierboven daarop aan:** gebruik 10 hoogtes van ≈ 0,10 m tot zo hoog als het statief toelaat. Het labjournaal (`G_val_ingevuld.ipynb`) is al aangepast.

---

## 7. Bestanden

| Bestand | Wat |
|---|---|
| `freefall/freefall.ino` | Officiële Arduino-code van de cursus |
| `G_val_ingevuld.ipynb` | **Labjournaal**, ingevuld: voorbereiding, theorie, meetplan, stopwatch-analyse, verwerking en strijdigheid. Bevat een cel met **nepdata** (`GEBRUIK_TESTDATA = True`): zet die op False en vul je eigen metingen in. |
| `log_arduino.py` | Leest de Arduino uit, schrijft naar `metingen.csv` en print een regel om in de notebook te plakken |

### ⚠️ Bedrading
De code start de tijd op **pin 8** en stopt op **pin 2**. Volgens het commentaar in de code zit de bovenste sensor op pin 2, maar dat stamt van de slingerversie. Bij een vrije val moet de sensor die de kogel **als eerste** passeert op **pin 8**. Krijg je tijden van seconden in plaats van tienden van seconden? Dan zijn ze omgewisseld.

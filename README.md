# Modelis no sistēmas datiem

Patstāvīgais darbs: pilna ķēde no neapstrādātiem datiem līdz modelim un secinājumiem.

## Ko projekts dara
Izmanto datu centra serveru telemetrijas datus (`DC_Fact_Telemetry.csv`, 10 000 mērījumu: elektroenerģijas
patēriņš kWh, CPU noslodze, temperatūra un sistēmas trauksmes), notīra tos (`tirisana.py`) un apmāca
lēmumu koku (`modelis.py`), kas mēģina prognozēt, vai mērījumā bija **vismaz viena sistēmas trauksme**.
Rezultāts tiek salīdzināts ar bāzes līniju (vienmēr nosaukt biežāko atbildi). Modelis bāzes līniju
nepārspēj, un tas ir skaidri aprakstīts failā `rezultati.md`.

## Kā palaist
```bash
pip install pandas scikit-learn
python tirisana.py   # nolasa dati/DC_Fact_Telemetry.csv, izveido tirs.csv, izvada rindu skaitu pirms un pēc
python modelis.py    # nolasa tirs.csv, apmāca modeli, izvada precizitāti blakus bāzes līnijai
```

## Vajadzīgās Python bibliotēkas
- pandas
- scikit-learn

## Struktūra
```
dati/DC_Fact_Telemetry.csv   neapstrādātā datu kopa (nemainīta)
dati/AVOTS.txt               avots, lejupielādes datums, licence
tirisana.py                  datu tīrīšana -> tirs.csv
modelis.py                   modelis un bāzes līnija
tirs.csv                     sakārtotie dati
rezultati.md                 interpretācija un lēmums
```

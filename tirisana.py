"""tirisana.py - nolasa neapstrādātos datus (dati/DC_Fact_Telemetry.csv) un saglabā sakārtotu failu tirs.csv.
Oriģinālo failu šis skripts nemaina - tas tiek tikai nolasīts."""

import pandas as pd

SAKUMA_FAILS = "dati/DC_Fact_Telemetry.csv"
REZULTATA_FAILS = "tirs.csv"

df = pd.read_csv(SAKUMA_FAILS)
rindas_sakuma = len(df)
print("Rindu skaits sākumā:", rindas_sakuma)
print("Trūkstošās vērtības pa kolonnām:")
print(df.isna().sum()[df.isna().sum() > 0])

# 1. solis: izmetam rindas, kurām trūkst System_Alerts, jo šī kolonna ir mūsu mērķis (trauksmes ir/nav)
#    un rindai bez zināmas atbildes modelis nevar ne mācīties, ne tikt pārbaudīts (trūkst ~20 % rindu).
df = df.dropna(subset=["System_Alerts"])

# 2. solis: meklējam dublikātus, ignorējot Telemetry_ID, jo šis ID ir unikāls katrai rindai un
#    slēptu pilnīgi vienādus mērījumus; šajos datos dublikātu nebija, bet jāpārbauda.
dubl = df.drop(columns=["Telemetry_ID"]).duplicated().sum()
print("Atrasti dublikāti:", dubl)
df = df[~df.drop(columns=["Telemetry_ID"]).duplicated()]

# 3. solis: Date_ID ir saglabāts kā vesels skaitlis (piem. 20250814), tāpēc to pārvēršam par īstu
#    datumu un no tā izvelkam mēnesi un nedēļas dienu, kas var ietekmēt servera slodzi.
datums = pd.to_datetime(df["Date_ID"].astype(str), format="%Y%m%d")
df["menesis"] = datums.dt.month
df["nedelas_diena"] = datums.dt.dayofweek

# 4. solis: trūkstošos Power/CPU/Thermal aizpildām ar mediānu, jo trūkst līdz 9 % šo kolonnu
#    vērtību un mediāna ir noturīga pret retām galējām vērtībām (atšķirībā no vidējā).
#    (Mediānu rēķinām no visiem datiem; šeit tas ir pieņemami, jo mediāna neietekmē mērķa kolonnu.)
for kolonna in ["Power_Consumed_kWh", "Avg_CPU_Utilization_Pct", "Thermal_Reading_C"]:
    df[kolonna] = df[kolonna].fillna(df[kolonna].median())

# 5. solis: System_Alerts pārvēršam par veselu skaitli (tas bija decimālskaitlis, jo kolonnā bija NaN),
#    un izveidojam mērķi ir_trauksme (1 = vismaz viena trauksme), lai modelim būtu skaidra jā/nē atbilde.
df["System_Alerts"] = df["System_Alerts"].astype(int)
df["ir_trauksme"] = (df["System_Alerts"] > 0).astype(int)

# 6. solis: izmetam ID kolonnas un Date_ID, jo Telemetry_ID, Client_ID un Asset_ID ir tikai etiķetes
#    (skaitļu secībai nav jēgas), un datums jau ir pārveidots par mēnesi un nedēļas dienu.
df = df.drop(columns=["Telemetry_ID", "Client_ID", "Asset_ID", "Date_ID"])

df.to_csv(REZULTATA_FAILS, index=False)
print("Rindu skaits beigās:", len(df))
print("Izmesto rindu skaits:", rindas_sakuma - len(df))
print("Saglabāts:", REZULTATA_FAILS)

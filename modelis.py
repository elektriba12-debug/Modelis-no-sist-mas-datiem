"""modelis.py - nolasa tirs.csv, sadala datus treniņa un testa daļā, apmāca vienu
scikit-learn modeli (lēmumu koku) un salīdzina to ar bāzes līniju."""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("tirs.csv")

# System_Alerts NEDRĪKST būt pazīme, jo ir_trauksme ir izrēķināts tieši no tās (tā būtu "pavīršana").
y = df["ir_trauksme"]
X = df.drop(columns=["ir_trauksme", "System_Alerts"])

# 75 % treniņam, 25 % testam; stratify nodrošina līdzīgu klašu proporciju abās daļās.
X_tren, X_tests, y_tren, y_tests = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Neliels koks (max_depth=4), lai to var saprast un lai tas nepārmācās.
modelis = DecisionTreeClassifier(max_depth=4, random_state=42)
modelis.fit(X_tren, y_tren)
prognoze = modelis.predict(X_tests)
modela_precizitate = accuracy_score(y_tests, prognoze)

# Bāzes līnija: vienmēr nosaucam biežāko atbildi no TRENIŅA datiem un pārbaudām uz testa datiem.
biezaka = y_tren.mode()[0]
bazes_linija = (y_tests == biezaka).mean()

print(f"Treniņa rindas: {len(X_tren)}, testa rindas: {len(X_tests)}")
print(f"Bāzes līnija (vienmēr '{biezaka}'): {bazes_linija:.3f}   |   Modeļa precizitāte: {modela_precizitate:.3f}")
if modela_precizitate > bazes_linija:
    print("Modelis pārspēj bāzes līniju par", round(modela_precizitate - bazes_linija, 3))
else:
    print("Modelis NEPĀRSPĒJ bāzes līniju - tas ir derīgs rezultāts, bet modelis nedod pievienoto vērtību.")

# Kļūdu veidi (vajadzīgi rezultati.md): 1 = "ir trauksme" ir pozitīvā klase.
tn, fp, fn, tp = confusion_matrix(y_tests, prognoze).ravel()
print(f"Kļūdu matrica: pareizi 'trauksme'={tp}, pareizi 'nav trauksmes'={tn}, "
      f"viltus trauksme (prognoze 'trauksme', patiesībā nav)={fp}, "
      f"nepamanīta trauksme (prognoze 'nav', patiesībā bija)={fn}")
print(f"Cik reižu modelis vispār prognozēja 'trauksme': {int(prognoze.sum())} no {len(prognoze)}")

# Korelācija ar mērķi: ja visi skaitļi ir ap 0, tad pazīmes ar trauksmēm gandrīz nav saistītas.
print("Korelācija ar ir_trauksme:")
print(df.drop(columns=["System_Alerts"]).corr()["ir_trauksme"].drop("ir_trauksme").round(3).to_string())

print("Pazīmju svarīgums:")
for nosaukums, svars in sorted(zip(X.columns, modelis.feature_importances_), key=lambda p: -p[1]):
    print(f"  {nosaukums}: {svars:.3f}")

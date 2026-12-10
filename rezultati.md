# Rezultāti un interpretācija

## 1. Kas ir šie dati un no kurienes tie nāk?
Fails `DC_Fact_Telemetry.csv` ir datu centra infrastruktūras telemetrija: 10 000 mērījumu ar kolonnām
`Power_Consumed_kWh` (elektroenerģijas patēriņš), `Avg_CPU_Utilization_Pct` (vidējā CPU noslodze),
`Thermal_Reading_C` (temperatūra), `System_Alerts` (sistēmas trauksmju skaits 0-3) un identifikatori
(`Telemetry_ID`, `Date_ID`, `Client_ID`, `Asset_ID`). Datus ņēmu no GitHub repozitorija
`wangui-data/infrastructure-performance-monitoring-analysis` (sīkāk `dati/AVOTS.txt`). Licence repozitorijā nav
norādīta, un avots nepasaka, vai tie ir reāli mērījumi vai ģenerēti dati.

## 2. Kas ar datiem bija nepareizi un ko es izdarīju?
- **Trūkstošas vērtības:** `System_Alerts` - 1976, `Avg_CPU_Utilization_Pct` - 845, `Power_Consumed_kWh` - 513,
  `Thermal_Reading_C` - 199. Rindas, kurām trūka `System_Alerts` (mērķis), izmetu, jo bez atbildes tās nav
  izmantojamas. Pārējos trūkumus aizpildīju ar kolonnas mediānu, lai nezaudētu vēl vairāk rindu.
- **Nepareizs datu tips:** `Date_ID` bija vesels skaitlis (piem. 20250814). Pārvērtu par datumu un izvilku
  mēnesi un nedēļas dienu. `System_Alerts` bija decimālskaitlis (NaN dēļ); pārvērtu par veselu skaitli.
- **Dublikāti:** pārbaudīju (neņemot vērā Telemetry_ID), atrasti 0.
- **ID kolonnas** (`Telemetry_ID`, `Client_ID`, `Asset_ID`) izmetu, jo tās ir tikai etiķetes.
- Rindas: **10 000 -> 8 024** (izmestas 1976).

## 3. Ko modelis prognozē un cik labi?
Modelis (lēmumu koks, max_depth=4) prognozē, vai mērījumā ir **vismaz viena sistēmas trauksme**
(`ir_trauksme`), pēc patēriņa, CPU noslodzes, temperatūras, mēneša un nedēļas dienas. Kolonna
`System_Alerts` netiek izmantota kā pazīme, jo mērķis ir izrēķināts tieši no tās.
Testa kopā (2006 rindas):

| | Precizitāte |
|---|---|
| Bāzes līnija (vienmēr "nav trauksmes") | **0,581** |
| Modelis | **0,580** |

**Modelis bāzes līniju NEPĀRSPĒJ.** Tas ir derīgs rezultāts, bet nozīmē, ka modelis nedod nekādu pievienoto
vērtību. Modelis gandrīz vienmēr atbild "nav trauksmes" (tikai 24 no 2006 reizēm prognozēja trauksmi), un
tāpēc tā precizitāte sakrīt ar bāzes līniju. No 841 reālām trauksmēm tas atrada tikai 11 (~1 %).
Korelācijas starp pazīmēm un trauksmi ir ap 0, tātad dotie mērījumi trauksmes nepaskaidro.

## 4. Ko es darītu ar prognozi reālā sistēmā?
Ja modelis darbotos labi, es to pieslēgtu telemetrijas plūsmai: kad prognoze būtu "trauksme būs", sistēma
automātiski izveidotu tehniķim uzdevumu pārbaudīt konkrēto serveri (dzesēšanu, ventilatorus, barošanu), pirms
trauksme nostrādā. **Šī modeļa gadījumā to nedarītu**, jo tas bāzes līniju nepārspēj, un uzdevumi būtu nejauši.

## 5. Kas notiek, ja modelis kļūdās?
- **Nepamatota trauksme:** tehniķis tiek nosūtīts pie servera, kuram nekas nekaiš. Maksā darba laiku un
  traucē citiem uzdevumiem; ja tādu ir daudz, cilvēki sāk ignorēt visus brīdinājumus.
  Testā tādu bija 13.
- **Nepamanīta problēma:** trauksme notiek bez brīdinājuma, un serveris var pārkarst vai atteikties,
  radot dīkstāvi un datu zudumu risku. Testā tādu bija 830 (99 % no visām trauksmēm).
- **Kurš sliktāks:** nepamanīta problēma, jo atteice kaitē klientiem un maksā vairāk nekā viena
  tehniķa stunda. Šis modelis gandrīz visas problēmas nepamana, tāpēc tas arī nedrīkst aizstāt esošo uzraudzību.

## 6. Ko ar šo modeli NEDRĪKST darīt
Nedrīkst to izmantot, lai samazinātu apkopes vai uzraudzību serveriem, kuriem modelis saka "nav trauksmes".
Tas to saka gandrīz katram serverim un nepamana 99 % trauksmju, tāpēc tā "nav trauksmes" neko nenozīmē.

## Pašvērtējums
Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim un godīgi noskaidrot, ka modelis bāzes līniju
nepārspēj (0,580 pret 0,581), nevis meklēt veidu, kā skaitli "uzpuškot". Neizdevās atrast datus, kuros
pazīmes patiešām paskaidro trauksmes, un neesmu pārliecināts par datu izcelsmi, jo avots nepasaka, vai tie ir reāli.
Nākamreiz sākumā pārbaudītu korelācijas un datu izcelsmi, pirms izvēlos mērķi, un izmēģinātu citu mērķi,
piemēram, enerģijas patēriņu.

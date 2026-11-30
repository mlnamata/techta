# 05 — První produkt: Techta Track

Telemetrická jednotka pro stavební stroje a nářadí + dashboard správy flotily.

## Pro koho

| Zákazník | Bolest | Co mu dáme |
| :--- | :--- | :--- |
| Půjčovna strojů | Neví, kde stroje jsou, kolik reálně běžely, kdy na servis. Krádeže. | Poloha, motohodiny, výpis provozu pro fakturaci, upozornění na servis a pohyb mimo pracovní dobu. |
| Stavební firma s vlastní flotilou | Stroje leží nevyužité na jiné stavbě. Kupuje nové místo přesunu. | Přehled využití podle staveb, kdo má co, servisní historie. |
| Výrobce nebo prodejce strojů | Nemá data o tom, jak se jeho stroje používají. | Bílá značka (white-label) telemetrie do jeho strojů. |

Konkurence: Trackunit, Hilti ON!Track, telematika výrobců strojů. V ČR firmy zaměřené na vozidla (např. GPS Dozor, Webdispečink). Naše pozice: **jednoduché, levné, zaměřené na menší stroje a půjčovny v ČR/SK, české rozhraní a podpora**.

## Produktové varianty

| Varianta | Napájení | Funkce | Použití |
| :--- | :--- | :--- | :--- |
| **Track Power** | 12/24 V ze stroje | GNSS, motohodiny (zapalování/vibrace), otřesy, CAN volitelně | Míchačky, omítačky, kompresory, minibagry |
| **Track Tag** | vlastní baterie, roky provozu | Poloha několikrát denně, pohyb | Nářadí, kontejnery, lešení, přívěsy |

## MVP (verze 1, do 3 měsíců)

Hardware:
- Předcertifikovaný LTE-M/NB-IoT modul s GNSS.
- Akcelerometr (detekce chodu a otřesů).
- Krabička IP67, odolná vibracím. Nejdřív koupená standardní, později vlastní.
- Montáž bez zásahu do elektroniky stroje (2 vodiče nebo magnet).

Firmware:
- Bezpečná aktualizace na dálku (OTA) **od první verze**.
- Šifrovaná komunikace, unikátní klíč pro každé zařízení.
- Úsporný režim.

Software (web, mobil jako responzivní web):
- Mapa strojů, historie pohybu.
- Motohodiny a využití podle dnů.
- Upozornění: servis, pohyb mimo pracovní dobu, opuštění oblasti (geofence).
- Export dat (CSV, API). Splní Data Act a zákazníci to chtějí.
- Uživatelé a role (vedoucí, technik, účetní).

Nepouštět se do: vlastní mobilní aplikace, AI predikcí, napojení na ERP. To až podle zpětné vazby.

## Ceník (návrh k ověření)

| Položka | Návrh ceny | Poznámka |
| :--- | :--- | :--- |
| Track Power (jednotka) | 2 500–4 000 Kč | Kusový náklad cíl do 1 200 Kč |
| Track Tag | 1 000–1 800 Kč | |
| Předplatné | 150–290 Kč/jednotka/měsíc | Včetně SIM a dat |
| Instalace | dle dohody nebo zdarma u pilotu | |

Ceny ověřit v rozhovorech se zákazníky a podle konkurence. Hlavní hodnota firmy je **opakovaný příjem z předplatného**, ne marže z hardwaru.

## Pilotní program

1. 3–5 pilotních firem, každá 10–20 jednotek.
2. 2–3 měsíce zdarma nebo se slevou, výměnou za zpětnou vazbu a referenci.
3. Písemná pilotní smlouva: co dodáme, co čekáme, za kolik pokračují po pilotu.
4. Cíl: 2 z nich převést na placené předplatné.

## Technická architektura (doporučení)

- Data ze zařízení → MQTT nebo CoAP přes LTE-M → cloud v EU (kvůli GDPR).
- Malé řešení: jeden server nebo spravované služby (databáze časových řad, např. PostgreSQL + TimescaleDB).
- Logování a monitoring od začátku.
- Evidence verzí firmwaru a seznam komponent (SBOM) kvůli CRA.

# 04 — Certifikace a regulace

Bez tohoto nelze v EU legálně prodat ani jeden stroj nebo IoT jednotku. Termíny platnosti předpisů se mění, proto ověřit před každým uvedením produktu na trh.

## Přehled podle pilířů

| Předpis | Techta Track (IoT) | Omítačka a stroje | OEM nářadí | 3D tiskárna |
| :--- | :---: | :---: | :---: | :---: |
| Nařízení o strojních zařízeních (EU) 2023/1230 | – | ✔ | ✔ | ✔ |
| EMC (2014/30/EU) | ✔* | ✔ | ✔ | ✔ |
| Nízké napětí LVD (2014/35/EU) | dle napájení | ✔ | ✔ | ✔ |
| Rádiová zařízení RED (2014/53/EU) + kyberbezpečnost (EN 18031) | ✔ | ✔ (s IoT) | ✔ (s tagem) | ✔ (s IoT) |
| RoHS (2011/65/EU) | ✔ | ✔ | ✔ | ✔ |
| Kyberodolnost CRA (EU) 2024/2847 | ✔ | ✔ (s IoT) | ✔ (s tagem) | ✔ |
| Data Act (EU) 2023/2854 | ✔ | ✔ (s IoT) | ✔ (s tagem) | ✔ |
| Baterie (EU) 2023/1542 | pokud má baterii | – | ✔ | – |
| Elektroodpad (zákon 542/2020 Sb.) | ✔ | ✔ | ✔ | ✔ |
| Obaly (zákon o obalech, nařízení PPWR) | ✔ | ✔ | ✔ | ✔ |
| Obecná bezpečnost výrobků GPSR (EU) 2023/988 | pokud i spotřebitelům | – | ✔ | – |
| Hluk venkovních zařízení (2000/14/ES) | – | ověřit | ověřit | – |
| GDPR | ✔ (poloha strojů = často poloha lidí) | ✔ (s IoT) | – | – |

\* EMC u rádiového zařízení je pokryté pod RED.

## Na co si dát pozor

### Strojní zařízení: změna pravidel v lednu 2027
Nové **nařízení (EU) 2023/1230** se použije od **20. 1. 2027** a nahradí směrnici 2006/42/ES. Naše první stroje vyjdou už po tomto datu, proto rovnou dělat technickou dokumentaci podle nového nařízení. Novinky: digitální návod je přípustný, nové požadavky na software ovlivňující bezpečnost a na kyberbezpečnost řídicích systémů.

Postup u omítačky (typicky bez notifikované osoby):
1. Analýza a posouzení rizik (EN ISO 12100).
2. Návrh podle harmonizovaných norem (elektrická výzbroj strojů EN 60204-1, bezpečnostní části řízení EN ISO 13849-1).
3. Technická dokumentace, návod v češtině a v jazyce každé země prodeje.
4. EU prohlášení o shodě, značka CE, typový štítek.

### IoT jednotka: certifikovaný modul nestačí
Použití předcertifikovaného LTE-M/NB-IoT modulu výrazně zlevní testy, ale **finální výrobek** stále potřebuje vlastní posouzení shody podle RED. Od 1. 8. 2025 platí i kyberbezpečnostní požadavky (normy EN 18031): žádná výchozí hesla, šifrovaná komunikace, bezpečná aktualizace firmwaru.

### Kyberodolnost (CRA)
Povinnost **hlásit aktivně zneužívané zranitelnosti** platí od **11. 9. 2026**, plné požadavky od **11. 12. 2027**. Prakticky to znamená:
- seznam komponent softwaru (SBOM),
- proces pro řešení zranitelností,
- bezpečnostní aktualizace po dobu podpory produktu.

Nastavit od začátku, dodatečně je to drahé.

### Data Act
U propojených výrobků (každý stroj s telemetrií) má uživatel právo na přístup k datům, která stroj generuje. Výrobky uvedené na trh **po 12. 9. 2026** musí být navržené tak, aby data byla uživateli přístupná. Pro Techtu to znamená export dat z dashboardu a API. Zákazníci to ocení.

### Odpovědnost za vadné výrobky
Nová směrnice (EU) 2024/2853 se vztahuje i na **software a aktualizace**. Platí pro výrobky uvedené na trh od 9. 12. 2026. Proto mít pojištění a evidenci verzí firmwaru.

### Výrobce = povinnosti k odpadu
Jako výrobce (i u OEM pod naší značkou) se registrujeme a platíme kolektivním systémům:
- elektrozařízení (např. ELEKTROWIN, REMA, ASEKOL),
- baterie (např. ECOBAT, REMA),
- obaly (EKO-KOM).

## Rozpočet na shodu (orientačně)

| Položka | Cena |
| :--- | :--- |
| Předtestování EMC/RED IoT jednotky v laboratoři | 30–100 tis. Kč |
| Plná zkouška RED + EMC + bezpečnost | 150–400 tis. Kč |
| Technická dokumentace omítačky (s konzultantem) | 50–200 tis. Kč |
| Zkoušky elektrické výzbroje a hluku stroje | 50–200 tis. Kč |

Laboratoře v ČR: například EZÚ (Elektrotechnický zkušební ústav), Strojírenský zkušební ústav (SZÚ). Ověřit ceny a termíny.

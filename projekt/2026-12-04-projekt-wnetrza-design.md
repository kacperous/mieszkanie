# Projekt wnętrza – mieszkanie 2.C9.07 (Osiedle Filo, Łódź)

Data: 2026-12-04
Model bazowy: scena Blender „Scene” (ściany, okna, grzejniki, gniazdka 1:1 ze zdjęć odbioru).

## 1. Cel i powód

Urządzić całe mieszkanie (51,74 m², 2 osoby) w stylu z referencji „Przytulna kuchnia z jadalnią w ciepłym świetle.png”, tak żeby:
- dało się je obejrzeć w Blenderze 1:1 (rzut, rendery z kamer w każdym pomieszczeniu),
- każdy kupowany mebel/sprzęt miał realny wymiar i link do sklepu (IKEA, Castorama, Leroy Merlin, Agata, JYSK, RTV Euro AGD, Media Expert itp.),
- mieściło się w ok. 50 000 zł na meble i wyposażenie (część rzeczy już kupiona).

## 2. Styl

**Ciepły mid-century modern z nutą skandynawską / japandi.**
- Kuchnia: białe fronty ramowe (shaker), mosiężne/złote uchwyty-relingi, biały blat, płytki „cegiełka” (subway) w połysku, podszafkowe LED 2700 K.
- Drewno: orzech / ciemny dąb na meblach wolnostojących (stół, krzesła, szafki nocne, rama łóżka), jasny naturalny dąb na podłodze.
- Ściany: ciepła biel / greige; ściana akcentowa z białej cegły (płytki cegłopodobne) w salonie.
- Tekstylia: len, bawełna, boucle w kolorze owsianym; dywany jutowe i pasiaste, wełniany w sypialni.
- Światło: wyłącznie ciepłe 2700 K, papierowe kule (lampion), kinkiety, taśmy LED, brak zimnych plafonów.
- Dodatki: rośliny (monstera, eukaliptus, fikus), ceramika, plakaty w ramach z drewna.

## 3. Cele, nie-cele, anty-cele

Cele:
- Wszystkie wymagania z listy (sekcja 5) w modelu i na liście zakupów.
- Zachowanie istniejących instalacji (podejścia wod-kan, gniazdka, punkty świetlne) – meble układane pod nie, nie odwrotnie.
- Przytulnie, ciepło, funkcjonalnie dla dwóch osób pracujących zdalnie.

Nie-cele:
- Projekt wykonawczy instalacji (przeróbki elektryki/hydrauliki) – tylko wskazanie, gdzie co podłączyć.
- Wycena robocizny (glazurnik, montaż), farb, płytek i paneli w budżecie mebli – liczone osobno.

Anty-cele (porażka, nawet jeśli „działa”):
- Mebel kolidujący z grzejnikiem, drzwiami, oknem albo zasłaniający gniazdko, którego nie da się przenieść.
- Zimne, „hotelowe” światło lub szaro-chłodna kolorystyka.
- Ciasnota: przejścia węższe niż 75 cm na głównych ciągach.
- Produkty bez wymiarów/bez linku albo nieosiągalne w Polsce.

## 4. Ograniczenia z modelu (twarde)

Układ współrzędnych jak w modelu: x – wschód w modelu (od ściany sypialni), y – w stronę balkonów, metry, wysokość pomieszczenia 2,64.

| Element | Położenie | Wpływ na projekt |
|---|---|---|
| Grzejnik łazienka (drabinka 50×120) | ściana pd., x 0,24–0,74, z 1,15–2,35 | brak słupka pralka+suszarka; pralka i suszarka obok siebie pod blatem |
| Podejścia pralki | ściana pd. łazienki, x ≈ 0,6, z 0,42–0,55 | pralka pod drabinką |
| Podejścia WC | ściana zach. łazienki, y ≈ 1,0 | WC podwieszane na stelażu |
| Podejścia przy pn.-zach. narożniku łazienki | y 2,65–2,80, z 0,55 | bateria prysznicowa |
| Kuchnia: gniazdo okapu + płyty | ściana wsch. salonu, y ≈ 1,23 | płyta indukcyjna na ścianie wsch., środek y 1,23 |
| Kuchnia: gniazdo blatowe | ściana wsch., y ≈ 2,14, z 1,15 | ekspres do kawy |
| Kuchnia: podejścia zlewu i zmywarki | ściana pd. salonu, x ≈ 6,6–6,9 | zlew x 6,45–7,05, zmywarka obok |
| Szacht kuchenny | x 7,05–7,84, y 0–0,63 | dwa niezależne ciągi szafek (nie ma narożnika L) |
| Grzejnik salon 100×60 | ściana wsch., y 5,92–6,92 | żadnych mebli wyższych niż 0,1 m przed nim |
| Grzejnik sypialnia 70×60 | ściana pn., x 0,70–1,40 | szafka nocna max do x 0,65 lub stolik niski |
| Grzejnik biuro 40×60 | ściana zach., y 6,47–6,87 | biurko nie zasłania go od frontu |
| Parapet okna biura | z 0,66 | biurko pod oknem zasłania dolną szybę (świadomie akceptowane) |
| Punkty świetlne na suficie | sypialnia (1,54; 5,14), biuro (4,17; 5,60), salon (6,55; 5,90) i (6,55; 3,60), kuchnia (6,20; 1,60), przedpokój (3,20; 1,50), łazienka (1,03; 1,55) | lampy wiszą w tych punktach |

## 5. Wymagania użytkowników (zebrane)

- Łazienka: prysznic (obowiązkowo), pralka, suszarka elektryczna (nad lub pod pralką bez kolizji z grzejnikiem → patrz decyzja 6.5), WC, umywalka.
- Sypialnia: łóżko, półka nad łóżkiem z rzutnikiem na ścianę, szafy na ubrania.
- Kuchnia: płyta (w zgłoszeniu „pralka” – przyjęto płytę indukcyjną), zmywarka, lodówka, ekspres do kawy, zlew, szafki.
- Jadalnia: stół rozkładany.
- Salon: kanapa, telewizor, PS5.
- Biuro: dwa biurka 120×70, szafki, tablica korkowa, mapa świata ze zdjęciami i zaznaczonymi miejscami.
- Przedpokój: szafy; zakrycie zestawu smart home + bezpieczników.
- Wszędzie: podłoga – panele w jodełkę (nie parkiet), ciepłe oświetlenie, dywany.

## 6. Układ pomieszczeń (decyzje)

### 6.1 Przedpokój (8,72 m²)
- Szafa wnękowa na ścianie pd. między szachtem a drzwiami wejściowymi: x 2,55–4,03, głębokość 0,60, wysokość do sufitu; system IKEA PAX 100+50, fronty ramowe białe, uchwyty mosiężne.
- Ściana pn. przedpokoju (y 2,43, x 3,76–5,27): szafka na buty 120×35, nad nią lustro okrągłe Ø60–80 w złotej ramie, wieszaki ścienne, ławka/pufa.
- Ściana zach. (łazienkowa) obok drzwi łazienki: lustro pełnej wysokości lub wieszak.
- Zabudowa skrzynki smart home + bezpieczniki: płytka szafka/maskownica w kolorze ściany lub kontynuacja frontów szafy (położenie skrzynki – do potwierdzenia, sekcja 9).
- Oświetlenie: 2–3 reflektorki/oprawa na szynie w ciepłej barwie w punkcie (3,20; 1,50).

### 6.2 Salon z aneksem (17,65 m²)
Strefy od wejścia: kuchnia (y 0–2,63) → jadalnia (y 2,7–4,4) → wypoczynek (y 4,4–7,07).

Kuchnia (IKEA METOD, fronty ramowe białe, uchwyty mosiężne, blat biały/jasny kamień, płytki subway białe połysk, LED pod szafkami):
- Ciąg A, ściana pd., x 5,27–7,05: lodówka wolnostojąca (kupiona) w miejscu 62 cm z panelem bocznym i szafką nad nią (x 5,27–5,89) → zmywarka 60 do zabudowy (x 5,87–6,45) → szafka zlewozmywakowa 60 ze zlewem jednokomorowym i baterią w złocie (x 6,45–7,05).
- Ciąg B, ściana wsch., y 0,63–2,63, głębokość 0,60: szafka 30 (cargo) → szafka 60 z piekarnikiem pod płytą indukcyjną (środek y 1,23) → szafka 60 z szufladami → szafka 50 z ekspresem na blacie (y ≈ 2,1).
- Szafki górne nad oboma ciągami (głęb. 37, wys. 80–100, do ~2,30), okap podszafkowy/teleskopowy nad płytą.
- Półka otwarta z drewna nad zlewem zamiast szafki górnej (wg uznania przy modelowaniu, decyzja wykonawcy).

Jadalnia:
- Stół rozkładany, orzech/ciemny dąb, ok. 120×80 → 160–180, krótszym bokiem przy ścianie wsch. (x 6,64–7,84, y 3,35–4,15 – 70 cm odstępu od końca ciągu B na krzesło); 4 krzesła giętkie drewniane z tapicerowanym siedziskiem (2 przy rozłożeniu dostawiane).
- Nad stołem papierowa lampa-kula Ø45–55 w punkcie (6,55; 3,60) – dokładnie jak w referencji.
- Dywan jutowy/pasiasty 160×230 pod stołem.

Wypoczynek:
- Kanapa 3-osobowa ~200×90, len/boucle owsiany, przy ścianie zach. (x 5,27–6,17, y 4,25–6,25) – plecami do ściany akcentowej z białej cegły (cegła na ścianie zach. od y 2,43 do 7,07).
- TV 55" na ścianie wsch., środek y ≈ 5,2, wys. środka ~1,1; pod nim szafka RTV 120 cm niska (y 4,6–5,8 – kończy się przed grzejnikiem) z PS5 i miejscem na pady.
- Stolik kawowy owalny orzech ~90×50, dywan wełniany/berber 160×230.
- Przy balkonie (x 5,3–6,0, y 6,3–7,0): lampa podłogowa z papierowym kloszem + duża monstera.
- Lampa sufitowa w punkcie (6,55; 5,90): papierowy lampion lub plafon z tkaniny; taśma LED za TV.

### 6.3 Sypialnia (11,87 m²)
- Łóżko 160×200 (rama ~170×210), drewno orzech/dąb lub tapicerowane len; wezgłowie przy ścianie zach. (x 0–2,10, y 4,35–6,05).
- Szafa przesuwna IKEA PAX 200×66×236 z frontami przesuwnymi (np. ramowe/HASVIK białe lub z ratanem), na ścianie pd. x 0–2,00 (przesuwne, bo nie ma miejsca na skrzydła).
- Szafki nocne ~40 cm: pd. (y 3,90–4,33) przy podwójnym gniazdku (y 4,40), pn. (y 6,07–6,50).
- Półka nad łóżkiem (~120–160×20, z ≈ 1,10) na ścianie zach. z rzutnikiem (projektor typu smart, np. Xgimi/Dangbei) wyświetlającym na ścianę wsch. (y ≈ 4,4–6,4) – ściana wsch. pomalowana na gładko na biało (pas projekcyjny).
- Kinkiety nad szafkami nocnymi (ciepłe, z ramieniem), papierowa lampa w punkcie (1,54; 5,14).
- Dywan wełniany 200×300 pod łóżkiem, zasłony lniane do podłogi przy drzwiach balkonowych.

### 6.4 Biuro (8,10 m²)
- Biurko 1 (120×70) pod oknem: x 3,36–4,56, y 6,20–6,90 – odsunięte od grzejnika (wystaje do x 3,34) i stojące przed linią filara (y 6,91).
- Biurko 2 (120×70) na ścianie zach.: x 3,19–3,89, y 4,30–5,50 (krzesła obu biurek nie nachodzą na siebie); nad nim tablica korkowa ~120×80.
- Krzesła biurowe ergonomiczne × 2.
- Ściana wsch. (y 4,30–6,85): mapa świata ~150×100 (korkowa lub na płycie) z pinezkami i zdjęciami z podróży, oświetlona listwą/kinkietem-obrazem.
- Wnęka przy szachcie (x 4,18–5,15, y 2,55–3,21, głęb. 0,66): regał/szafka do sufitu ~90 szer. na segregatory, drukarkę, sprzęt.
- Wąska nisza (x 3,19–3,76, y 3,21) – regał 40–50 cm.
- Dywan 140×200, lampka biurkowa mosiężna ×2, papierowa lampa w punkcie (4,17; 5,60).

### 6.5 Łazienka (5,40 m²)
- Pralka (60×60×85) pod drabinką, obok suszarka z pompą ciepła (60×60×85), x 0,16–1,36 na ścianie pd.; nad nimi wspólny blat (z ≈ 0,90) – drabinka zaczyna się 25 cm nad blatem, brak kolizji. Nad blatem nie ma szafek (grzejnik).
- WC podwieszane, środek y 1,00 na ścianie zach.
- Umywalka z szafką ~60×45 (orzech lub biel ramowa) na ścianie zach., y 1,30–1,90, nad nią lustro z oświetleniem / szafka lustrzana.
- Prysznic walk-in na całą szerokość przy ścianie pn.: y 2,19–3,09 (0,90×1,75), szyba stała ~100 cm od ściany zach., wejście od strony drzwi; odpływ liniowy, deszczownica + słuchawka, bateria w złocie szczotkowanym (podejścia y 2,65–2,80).
- Płytki: ściany – biała „cegiełka” w strefie prysznica i za umywalką, reszta farba lateksowa; podłoga – terrazzo lub ciepły beż 60×60.

## 7. Podłogi, ściany, światło (wspólne)

- Panele laminowane w jodełkę, jasny/naturalny dąb, klasa AC4–AC5 z ochroną przed wodą (kuchnia, przedpokój): wszystkie pomieszczenia poza łazienką; listwy przypodłogowe białe wysokie.
- Ściany: ciepła biel/greige, sufit biały; cegła biała na ścianie zach. salonu.
- Wszystkie źródła 2700 K; w modelu: lampy z emisją + światło dzienne (słońce, niebo) i wariant wieczorny.

## 8. Podejścia do realizacji (wybrane: C)

- A – wszystko modelowane parametrycznie: wymiary 1:1, spójność, ale dekoracje uproszczone.
- B – gotowe modele z sieci: najbardziej realistyczne, ale przypadkowe wymiary/styl, ciężkie pliki, Sketchfab wymaga klucza API.
- **C – hybryda (wybrana przez użytkownika):** meble i zabudowy modelowane parametrycznie w wymiarach produktów; tekstury (dąb w jodełkę, orzech, cegła, len, juta, płytki) i dekoracje (rośliny, lampy, ceramika) z Poly Haven (CC0, integracja włączona).

Sposób budowy (decyzja wykonawcy): geometria generowana skryptem i wysyłana do żywego Blendera przez gniazdo dodatku (127.0.0.1:9876), kolekcje per pomieszczenie, materiały PBR; render Cycles z kamer w każdym pomieszczeniu (dzień + wieczór).

## 9. Ustalenia z użytkownikami

1. Skrzynka smart home + bezpieczniki: ściana pd. przedpokoju, bezpośrednio na zach. od drzwi wejściowych (okolice x 3,6–4,0). Szafa przedpokojowa zostaje skrócona: PAX 100 (x 2,55–3,55) + płytka szafka-maskownica ~45 cm (x 3,57–4,03, głęb. 25–30, do sufitu) z frontem jak szafa; wymiar skrzynki przyjęty 40×60 cm, środek z ≈ 1,6 (decyzja wykonawcy – do korekty po pomiarze).
2. Już kupione (standardowe wymiary, bez linków): pralka 60×60×85, suszarka 60×60×85, zmywarka 60 (przyjęta do zabudowy pod blat), lodówka (przyjęta wolnostojąca 60×65×190 – w kuchni zamiast słupka do zabudowy wolne miejsce 62 cm z panelem bocznym). Odliczone od budżetu.

## 10. Lista zakupów i budżet

Osobny plik `projekt/lista-zakupow.md` (tworzony w realizacji): pozycja, pomieszczenie, wymiar, cena orientacyjna, link, status (kupione/do kupienia). Ramowy podział budżetu ~50 000 zł:

| Obszar | Szacunek |
|---|---|
| Kuchnia: szafki + blat + zlew/bateria + oświetlenie | 9 000 |
| AGD kuchnia: płyta, piekarnik, okap, ekspres (lodówka i zmywarka kupione) | 6 500 |
| Łazienka: umywalka z szafką, lustro, WC ze stelażem, szyba prysznicowa, baterie, blat nad pralką (pralka i suszarka kupione) | 5 500 |
| Salon i jadalnia: kanapa, stół, krzesła, RTV, stolik, dywany | 8 500 |
| Sypialnia: łóżko + materac, szafa PAX, szafki, półka, dywan | 6 500 |
| Biuro: 2 biurka, 2 krzesła, regały, tablica, mapa | 3 500 |
| Przedpokój: szafa, szafka na buty, lustro, maskownica | 2 000 |
| Oświetlenie i dekoracje | 2 500 |
| **Razem** | **~44 000** (rezerwa ~6 000 na dekoracje/rośliny/zmiany) |

TV, PS5 i rzutnik – poza budżetem (zakładam, że są lub będą kupione osobno).

## 11. Kontrola kolizji (wykonana)

Sprawdzone: skrzydła drzwi (wejście, łazienka, sypialnia, biuro), grzejniki, filar biura, gniazdka, przejścia ≥ 75 cm na ciągach głównych. Poprawki: stół przesunięty o 20 cm na pn., biurko 1 odsunięte od grzejnika, biurko 2 przesunięte o 30 cm na pd. Odstęp pralka–WC: 20 cm (minimum dopuszczalne).

## 12. Pozostawione wykonawcy

- Dobór konkretnych modeli produktów w ramach wymiarów i budżetu (z linkami).
- Detale dekoracji, rozmieszczenie roślin, plakatów, tekstyliów.
- Ustawienia kamer, światła i renderów.

## 13. Zmiany po pierwszych renderach (2026-12-04, od użytkowników)

- Salon: TV 55" na ścianie zach. (cegła) przy gniazdku (y 5,40) – szafka RTV x 5,29–5,71, y 4,25–5,45 z otworem na kabel; kanapa na ścianie wsch. x 6,93–7,83, y 3,85–5,85 (kończy się przed grzejnikiem); zamiast stolika kawowego – okrągły stolik boczny Ø42 przy kanapie (przejście do balkonu 1,2 m).
- Jadalnia: zamiast stołu rozkładanego – blat barowy (półwysep) od ściany wsch.: x 6,24–7,84, y 2,63–3,30, wys. 92 cm, szafki od strony kuchni, nawis 27 cm, 2 hokery; lampa-kula nad blatem.
- Łazienka: suszarka na pralce w słupku (zestaw łączący) przy ścianie wsch. x 1,30–1,90 – drzwiczki otwierają się bez kolizji z WC; pod drabinką niski regał z koszami na pranie.

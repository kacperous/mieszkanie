# Projekt wnętrza 2.C9.07 – plan realizacji

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Umeblować i wykończyć model mieszkania w żywym Blenderze zgodnie z projektem oraz dostarczyć listę zakupów z linkami i rendery dzień/wieczór.

**Architecture:** Python 3 generuje siatki (bryły w metrach, układ współrzędnych modelu) per pomieszczenie i wysyła je do Blendera przez gniazdo dodatku `blender_mcp` (127.0.0.1:9876, JSON w liniach: `type`, `params`). Każdy mebel to obiekt z prostokątnym obrysem (bbox) rejestrowanym w module kolizji, który pytest sprawdza względem stref zakazanych (grzejniki, skrzydła drzwi, okna, gniazdka, przejścia). Tekstury i dekoracje z Poly Haven przez komendy dodatku.

**Tech Stack:** Python 3.13, pytest, numpy (bez bpy po stronie klienta), Blender 5.3 + blender_mcp, Cycles.

**Spec:** `projekt/2026-12-04-projekt-wnetrza-design.md`

## Global Constraints

- Jednostki: metry; wysokość pomieszczenia `H = 2.64`; podłoga gotowa na `z = 0`.
- Wymiary i położenia z sekcji 4 i 6 specyfikacji są wiążące; tolerancja kolizji 0,005 m.
- Przejścia na ciągach głównych ≥ 0,75 m.
- Światło wyłącznie 2700 K.
- Rzeczy kupione modelowane w wymiarach standardowych: pralka i suszarka 0,60×0,60×0,85, zmywarka 0,60×0,57×0,82 (pod blat), lodówka wolnostojąca 0,60×0,65×1,90.
- Budżet zakupów (bez rzeczy kupionych, TV, PS5, rzutnika) ≤ 50 000 zł.
- Zero komentarzy w kodzie.
- Nazwy obiektów w Blenderze: `<Pomieszczenie>_<Element>` (np. `Kuchnia_Zlew`), kolekcje: `Wyposazenie_<Pomieszczenie>`.
- Katalog nie jest repozytorium git – zamiast commitów: po każdym zadaniu kopia `projekt/blender/` do `projekt/blender_kopie/<NN>/`.

## Review Focus

1. Skrzydło drzwi (wejście, łazienka, sypialnia, biuro) wchodzące w mebel – oczekiwane: drzwi otwierają się do 90° bez kolizji → test `test_skrzydla_drzwi_wolne` (Task 2, uruchamiany po każdym pomieszczeniu).
2. Mebel przed grzejnikiem lub nad nim bliżej niż 0,10 m od jego frontu – oczekiwane: grzejnik odsłonięty → `test_grzejniki_odsloniete` (Task 2).
3. Gniazdko lub podejście zasłonięte meblem pełnym (bez otworu) – oczekiwane: dostęp do gniazdek przy blacie/za szafką RTV/przy łóżku → `test_gniazdka_dostepne` (Task 2).
4. Przejście węższe niż 0,75 m między meblami – oczekiwane: swobodny ruch → `test_przejscia` (Task 2).
5. Link w liście zakupów martwy lub produkt niedostępny w PL – oczekiwane: działający link do polskiego sklepu → `test_lista_zakupow_linki` (Task 11).

---

### Task 1: Biblioteka bazowa i przeniesienie modelu

**Files:**
- Create: `projekt/blender/bl.py`, `projekt/blender/geom.py`, `projekt/blender/siatka.py`, `projekt/blender/test_geom.py`
- Create: `projekt/blender/baza.py` (przeniesiony generator ścian/okien/grzejników ze scratchpada)

**Interfaces:**
- Produces: `bl.call(type: str, **params) -> dict`; `geom.G: dict[str, float]` (stałe ścian z modelu), `geom.POKOJE: dict[str, list[tuple]]` (prostokąty pomieszczeń); `siatka.M` z metodami `box(x0,x1,y0,y1,z0,z1)`, `cyl(cx,cy,r,z0,z1,n=16,axis='z')`, `geometry() -> dict`; `siatka.Obiekt(nazwa, kolekcja, material, m: M, bbox: tuple[6])`.

- [ ] **Step 1:** Test `test_metraz` – pola z `geom.POKOJE` równe 8,72 / 17,65 / 11,87 / 8,10 / 5,40 z tolerancją 0,015; `test_cyl_zamkniety` – `M.cyl` daje `n*2` wierzchołków i `n+2` ścian.
- [ ] **Step 2:** `pytest projekt/blender/test_geom.py` → FAIL (brak modułów).
- [ ] **Step 3:** Implementacja modułów; wartości z `scratchpad/fit.json` i `gen.py` wpisane jako stałe w `geom.py`.
- [ ] **Step 4:** pytest → PASS.
- [ ] **Step 5:** Kopia do `projekt/blender_kopie/01/`.

### Task 2: Kolizje i strefy zakazane

**Files:**
- Create: `projekt/blender/kolizje.py`, `projekt/blender/test_kolizje.py`

**Interfaces:**
- Consumes: `siatka.Obiekt`, `geom.G`
- Produces: `kolizje.STREFY: dict[str, list[bbox]]` (klucze `grzejniki`, `drzwi`, `okna`, `gniazdka`); `kolizje.sprawdz(obiekty: list[Obiekt]) -> list[str]` (opisy kolizji); `kolizje.przejscia(obiekty, pokoj) -> float` (najwęższe przejście); wszystkie testy parametryzowane listą `obiekty` z `meble.wszystkie()`.

- [ ] **Step 1:** Testy: `test_skrzydla_drzwi_wolne`, `test_grzejniki_odsloniete` (bufor 0,10 m przed frontem, cała wysokość grzejnika), `test_gniazdka_dostepne` (gniazdko nie w środku bbox mebla pełnego, chyba że mebel ma `otwor_na_gniazdko=True`), `test_przejscia` (≥ 0,75), `test_brak_nakladania` (bbox mebli z tolerancją 0,005), `test_w_obrysie_pokoju`. Fixture z jednym celowo kolidującym meblem → każdy test zwraca kolizję.
- [ ] **Step 2:** pytest → FAIL.
- [ ] **Step 3:** Implementacja; skrzydła jako ćwiartki okręgu przybliżone kwadratem promienia = szerokość skrzydła (wejście 0,90, pozostałe 0,80), kierunek otwierania: wejście i biuro – do środka pomieszczenia za drzwiami, łazienka i sypialnia – do wnętrza tych pomieszczeń.
- [ ] **Step 4:** pytest → PASS (fixture wykrywa kolizje, pusta lista mebli przechodzi).
- [ ] **Step 5:** Kopia `02/`.

### Task 3: Wykończenie – podłogi, ściany, płytki

**Files:**
- Create: `projekt/blender/wykonczenie.py`, `projekt/blender/materialy.py`

**Interfaces:**
- Produces: `materialy.utworz_wszystkie() -> None` (materiały: `Panel_jodelka_dab`, `Cegla_biala`, `Plytka_cegielka_biala`, `Plytka_podloga_lazienka`, `Orzech`, `Fronty_biale_shaker`, `Mosiadz`, `Len_owsiany`, `Juta`, `Welna_kremowa`, `Blat_bialy`, `Korek`); `wykonczenie.obiekty() -> list[Obiekt]`.

- [ ] **Step 1:** Test `test_jodelka_pokrywa_podloge` – suma pól paneli = suma pól pomieszczeń bez łazienki ± 0,2 m²; `test_cegla_sciana_zach_salonu` – obiekt cegły w x 5,27–5,29, y 2,43–7,07.
- [ ] **Step 2:** pytest → FAIL.
- [ ] **Step 3:** Jodełka geometrycznie (deski 0,10×0,60, 45°, przycięte do obrysu pokoju), tekstura dębu z Poly Haven (`wood_floor`/`oak_veneer` – wybór przy imporcie), cegła jako płytki 0,24×0,065 z fugą, płytki łazienki z mapą fug; listwy przypodłogowe białe 0,08.
- [ ] **Step 4:** pytest → PASS; wysłanie do Blendera; render `Kam_gora` bez stropu i ocena wizualna jodełki.
- [ ] **Step 5:** Kopia `03/`.

### Task 4: Kuchnia i jadalnia

**Files:** Create `projekt/blender/meble/kuchnia.py`, `projekt/blender/meble/jadalnia.py`, `projekt/blender/meble/__init__.py` (`wszystkie() -> list[Obiekt]`)

Wartości ze spec 6.2 i 9: ciąg A x 5,27–7,046 (lodówka 5,27–5,87, zmywarka 5,87–6,45, zlew 6,45–7,046), ciąg B x 7,236–7,836, y 0,632–2,632 (płyta środek y 1,23, ekspres y ≈ 2,1); szafki dolne 0,60×0,88+blat 0,04 (z 0,92), górne głęb. 0,37 z 1,45–2,30; okap nad płytą; listwa LED pod górnymi; płytki cegiełka z 0,92–1,45 na obu ścianach. Stół 1,20×0,80 x 6,636–7,836, y 3,35–4,15 (rozłożony 1,80 – osobny obiekt ukryty `Jadalnia_Stol_rozlozony`), 4 krzesła, lampa-kula Ø0,50 w (6,55; 3,60), dywan 1,60×2,30.

- [ ] **Step 1:** Testy: `test_kuchnia_elementy` (obecne: lodówka, zmywarka, zlew, płyta, piekarnik, okap, ekspres), `test_plyta_pod_okapem` (|y_plyty − 1,23| < 0,05), `test_zlew_przy_podejsciach` (x 6,6–6,9 w obrysie zlewu), oraz testy z Task 2 dla tych mebli.
- [ ] **Step 2:** pytest → FAIL.
- [ ] **Step 3:** Implementacja.
- [ ] **Step 4:** pytest → PASS; wysłanie; render `Kam_kuchnia` i nowej kamery z punktu widzenia referencji (`Kam_jadalnia_ref`: (5,6; 4,9; 1,5) → (7,2; 1,2; 1,0)).
- [ ] **Step 5:** Kopia `04/`.

### Task 5: Salon (wypoczynek)

**Files:** Create `projekt/blender/meble/salon.py`

Spec 6.2: kanapa 2,00×0,90 x 5,27–6,17, y 4,25–6,25; szafka RTV 1,20×0,42 przy ścianie wsch., y 4,6–5,8; TV 55" (1,23×0,71) środek y 5,2, z 1,10; PS5; stolik owalny 0,90×0,50; dywan 1,60×2,30; lampa podłogowa + monstera przy balkonie; taśma LED za TV.

- [ ] **Step 1:** Testy: `test_ps5_na_szafce`, `test_odleglosc_kanapa_tv` (1,5–2,2 m), testy z Task 2.
- [ ] **Step 2–4:** FAIL → implementacja → PASS; render `Kam_salon`.
- [ ] **Step 5:** Kopia `05/`.

### Task 6: Sypialnia

**Files:** Create `projekt/blender/meble/sypialnia.py`

Spec 6.3: łóżko 1,70×2,10 x 0–2,10, y 4,35–6,05 (materac 1,60×2,00); PAX przesuwna 2,00×0,66×2,36 x 0–2,00, y 3,209–3,869; szafki nocne 0,40×0,40×0,50 (y 3,90–4,30 i 6,08–6,48); półka 1,40×0,20 z 1,10 nad wezgłowiem z rzutnikiem; kinkiety ×2; dywan 2,00×3,00; zasłony lniane przy drzwiach balkonowych.

- [ ] **Step 1:** Testy: `test_rzutnik_na_polce`, `test_szafa_przesuwna_bez_skrzydel`, testy z Task 2.
- [ ] **Step 2–4:** FAIL → implementacja → PASS; render `Kam_sypialnia` + kamera od okna na łóżko.
- [ ] **Step 5:** Kopia `06/`.

### Task 7: Biuro

**Files:** Create `projekt/blender/meble/biuro.py`

Spec 6.4 (po korekcie): biurko 1 x 3,36–4,56, y 6,20–6,90; biurko 2 x 3,19–3,89, y 4,30–5,50 (oba 1,20×0,70, blat z 0,75); 2 krzesła; tablica korkowa 1,20×0,80 nad biurkiem 2; mapa świata 1,50×1,00 na ścianie wsch. (x 5,149) y 4,8–6,3, z 1,0–2,0, z ≥ 12 pinezkami-zdjęciami; regał we wnęce x 4,18–5,149, y 2,548–3,209 do z 2,30; regał 0,45 w niszy x 3,19–3,757 przy y 3,209; dywan 1,40×2,00; lampki biurkowe.

- [ ] **Step 1:** Testy: `test_dwa_biurka_120x70`, `test_mapa_na_scianie_wsch`, testy z Task 2.
- [ ] **Step 2–4:** FAIL → implementacja → PASS; render `Kam_biuro`.
- [ ] **Step 5:** Kopia `07/`.

### Task 8: Łazienka

**Files:** Create `projekt/blender/meble/lazienka.py`

Spec 6.5: pralka x 0,16–0,76 i suszarka x 0,76–1,36 (y 0–0,60), blat 1,20×0,62 z 0,86–0,90; WC podwieszane środek y 1,00 (0,36×0,54, z 0,40); umywalka z szafką 0,60×0,45 y 1,30–1,90; lustro z LED; prysznic y 2,188–3,088, szyba x 0,161–1,16 przy y 2,188, h 2,00; odpływ liniowy; deszczownica przy podejściach y 2,65–2,80; płytki.

- [ ] **Step 1:** Testy: `test_blat_pod_drabinka` (blat z_max ≤ 1,10), `test_pralka_przy_podejsciach`, `test_odstep_pralka_wc` (≥ 0,15), testy z Task 2.
- [ ] **Step 2–4:** FAIL → implementacja → PASS; render `Kam_lazienka`.
- [ ] **Step 5:** Kopia `08/`.

### Task 9: Przedpokój i maskownica skrzynki

**Files:** Create `projekt/blender/meble/przedpokoj.py`

Spec 6.1 + 9: PAX 1,00×0,60×2,36 x 2,55–3,55; szafka-maskownica 0,46×0,28×2,36 x 3,57–4,03 zakrywająca skrzynkę 0,40×0,60 (środek z 1,6); szafka na buty 1,20×0,35 przy y 2,43 (x 3,85–5,05), lustro Ø0,70, wieszaki, pufa; oprawa szynowa w (3,20; 1,50).

- [ ] **Step 1:** Testy: `test_skrzynka_zakryta` (bbox skrzynki wewnątrz bbox maskownicy), testy z Task 2 (szczególnie skrzydło drzwi wejściowych).
- [ ] **Step 2–4:** FAIL → implementacja → PASS; nowa kamera `Kam_przedpokoj` (3,0; 2,2; 1,5) → (4,0; 0,0; 1,2).
- [ ] **Step 5:** Kopia `09/`.

### Task 10: Oświetlenie i dekoracje

**Files:** Create `projekt/blender/swiatlo.py`, `projekt/blender/dekoracje.py`

Lampy w punktach z sekcji 4 specyfikacji jako obiekty z materiałem emisyjnym 2700 K + światła punktowe/obszarowe; LED pod szafkami kuchennymi, za TV; scena wieczorna (słońce wyłączone, niebo 0,05) i dzienna jako dwa ustawienia przełączane funkcją `ustaw_pore(pora: str)`; rośliny i ceramika z Poly Haven (`import_polyhaven_asset`), plakaty w ramach orzechowych.

- [ ] **Step 1:** Test `test_wszystkie_punkty_maja_lampe` (7 punktów sufitowych), `test_temperatura_2700`.
- [ ] **Step 2–4:** FAIL → implementacja → PASS.
- [ ] **Step 5:** Kopia `10/`.

### Task 11: Lista zakupów z linkami

**Files:** Create `projekt/lista-zakupow.md`, `projekt/blender/zakupy.json`, `projekt/blender/test_zakupy.py`

Każdy mebel/sprzęt z Task 4–10 dostaje wpis: pomieszczenie, nazwa produktu, wymiar, cena, link, status (`kupione` dla pralki, suszarki, zmywarki, lodówki). Wyszukiwanie w sklepach PL (IKEA, Castorama, Leroy Merlin, JYSK, Agata, Black Red White, Westwing, RTV Euro AGD, Media Expert).

- [ ] **Step 1:** Testy: `test_kazdy_mebel_ma_pozycje` (nazwy obiektów z `zakupy.json` ⊇ meble modelowane), `test_wymiary_zgodne` (±3 cm z modelem), `test_budzet` (suma `do kupienia` ≤ 50 000), `test_lista_zakupow_linki` (HTTP 200/3xx dla każdego linku, timeout 10 s).
- [ ] **Step 2–4:** FAIL → research i uzupełnienie → PASS; wygenerowanie `lista-zakupow.md` z JSON.
- [ ] **Step 5:** Kopia `11/`.

### Task 12: Rendery końcowe

**Files:** Output `rendery/projekt/<kamera>_<dzien|wieczor>.png`

- [ ] **Step 1:** Render każdej kamery pomieszczeniowej (8) w porze dnia i wieczoru, Cycles 128 próbek + denoise, 1200×1600 (pion) / 1600×1000 (rzut, iso).
- [ ] **Step 2:** Przegląd wizualny każdego renderu względem spec (styl, kolizje, światło); poprawki wracają do odpowiedniego zadania.
- [ ] **Step 3:** Pełny `pytest projekt/blender` → PASS.

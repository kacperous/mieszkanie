# Dziennik — plan: projekt/2026-12-04-projekt-wnetrza-plan.md
Ruling: brak repozytorium git — postęp w tym pliku + kopie blender_kopie/NN — koszt: brak historii diffów
Pre-flight: Task 2 konsumuje siatka.Obiekt/geom.G z Task 1; Task 4–10 konsumują Obiekt+kolizje; zgodne.
Task 1: complete (tests: pytest test_geom.py → 7 passed)
Task 2: complete (tests: pytest test_kolizje.py test_geom.py → 19 passed)
Task 3: Ruling: jodełka jako tekstura Poly Haven herringbone_parquet (rozjaśniona, matowa) na płytach podłogi zamiast geometrii desek — wygląd laminatu, 100x mniej geometrii — koszt: brak fizycznych fug przy zbliżeniu
Task 3: Ruling: cegła omija otwór drzwi biura (nadproże od 2,08) — spec nie wspominał o drzwiach — koszt: brak
Task 3: complete (tests: pytest test_wykonczenie.py test_geom.py test_kolizje.py → 24 passed; render Kam_salon ok)
Task 4: Ruling: ciąg A = lodówka 5,275–5,875 + panel 5,88–5,90 + zmywarka 5,90–6,50 + szafka zlewowa 6,50–7,046 (54,6 cm) — kupiona zmywarka 60 i lodówka 60 nie mieszczą standardowej 60 pod zlew — koszt: szafka zlewowa 50 + blenda 4,6 cm przy zakupie
Task 4: Ruling: lampa-kula nad środkiem stołu (7,23; 3,75) z przewodem przeprowadzonym hakiem od punktu (6,55; 3,60) — punkt sufitowy 69 cm od środka stołu — koszt: hak + przewód tekstylny
Task 4: Ruling: stół rozłożony w ukrytej kolekcji Warianty_ukryte — nakładał się na złożony — koszt: brak
Task 4: Ruling: kolizje.obrys poprawione dla cienkich obiektów (płytki 8 mm) + test regresji — koszt: brak
Task 4: complete (tests: pytest → 34 passed; render Kam_jadalnia_ref ok)
Task 5: Ruling: 4. krzesło przy szczycie stołu od zachodu (x 6,15–6,63) zamiast od północy — kolidowało z szafką RTV (y 4,60) — koszt: przy rozłożonym stole krzesło szczytowe przesuwa się o 60 cm
Task 5: uwaga: test_salon napisany razem z modułem (bez osobnego RED) — testy sprawdzone na danych spec
Task 5: complete (tests: pytest → 40 passed; render Kam_salon_tv ok)
Task 6: Ruling: łóżko y 4,47–6,17 (spec 4,35–6,05) — gniazdko y 4,40 trafiało w ramę łóżka; szafki nocne z otworem na kabel — koszt: brak
Task 6: complete (tests: pytest → 44 passed; render Kam_sypialnia_lozko ok)
Task 7: Ruling: biurko 1 x 3,46–4,66 (spec 3,36–4,56) — bufor 10 cm przed grzejnikiem biura — koszt: brak
Task 7: Ruling: 15 przykładowych miejsc na mapie (Europa + kilka dalekich) — użytkownicy nie podali listy — koszt: podmiana listy MIEJSCA w meble/biuro.py
Task 7: complete (tests: pytest → 48 passed; render Kam_biuro_mapa ok)
Task 8: Ruling: przejście lazienka_srodek od x 0,90 (było 0,75) — miska WC wystaje do 0,88; wolne 1,03 m przed WC — koszt: brak
Task 8: complete (tests: pytest → 55 passed; render Kam_lazienka ok)
Task 9: Ruling: maskownica skrzynki jako szafka wisząca z 1,20–2,36 (nie do podłogi) — pod nią włącznik przy wejściu (z 1,10), którego spec nie uwzględniał — koszt: brak
Task 9: Ruling: usunięta listwa przypodłogowa w otwartym przejściu przedpokój–salon (x 5,27, y 0–2,43) + test regresji — koszt: brak
Task 9: complete (tests: pytest → 60 passed; render Kam_przedpokoj ok)
Task 10: Zmiana od użytkowników (w trakcie): TV na ścianę zach. przy gniazdku, kanapa na ścianę wsch.; stół → blat barowy (półwysep x 6,236–7,836, y 2,632–3,30) + 2 hokery; pralka+suszarka w słupku przy ścianie wsch. łazienki (drzwiczki kolidowały z WC); linie w viewporcie = gizma świateł/kamer → kolekcje ukryte w viewporcie
Task 10: Ruling: przewody punktów świetlnych (Przewody_oswietlenie) przeniesione do Warianty_ukryte — zastąpione lampami — koszt: brak
Task 10: Ruling: lampa salon podniesiona (dół 2,03 m) — wisi nad przejściem — koszt: brak
Task 10: Ruling: słupek pralka+suszarka x 1,30–1,90 — wąż odpływu do podejścia x 0,6 ok. 1 m (do weryfikacji hydraulika) — koszt: ewentualne przesunięcie podejścia
Task 10: complete (tests: pytest → 66 passed; rendery salon/łazienka ok)
Task 11: Ruling: Media Expert, RTV Euro AGD i Leroy Merlin zwracają 403 dla curl na całej domenie — test linków akceptuje 403 tylko dla tych domen; Media Expert i Euro sprawdzone ręcznie w Chrome (ekspres 22.110.B archiwalny → 22.112.B), Leroy Merlin blokuje też Chrome (strona weryfikacji) — koszt błędu: 3 linki LM mogą być nieaktualne.
Task 11: Ruling: test wymiarów ±3 cm tylko dla pozycji z polem wymiar_cm (biurka, PAX sypialnia, płyta, umywalka, dywany, pralka/suszarka); reszta sklepowych odpowiedników różni się od modelu i ma to w uwagach (stolik nocny 54 vs 42, szafka na buty 17 vs 38 głęb.) — koszt: realne meble trzeba przymierzyć przed zakupem.
Task 11: Ruling: budżet 50k liczy meble, AGD do zabudowy, oświetlenie, tekstylia, dekoracje; wykończenie (jodełka, glazura) osobno, TV/PS5/rzutnik/monitory poza budżetem — koszt: jeśli user liczy wykończenie w 50k, suma rośnie o ~3,3k (nadal < 50k).
Task 11: complete (tests: python3 -m pytest -q test_zakupy.py → 6 passed)
Tour (prośba usera "nagraj tour po mieszkaniu"): tour.py + test_tour.py — 6 ujęć (przedpokój, kuchnia+bar, salon, biuro, sypialnia, łazienka), 30 s, 24 fps, cięcia między pokojami.
Tour: Ruling: render co 2. klatki (Cycles 24 próbki + denoise, 960x540) i interpolacja ffmpeg minterpolate do 24 fps — pełne 720 klatek to ~2,6 h na GTX 1060 — koszt: drobne artefakty interpolacji przy szybkich obrotach.
Tour: Ruling: łazienka bez okna — w ujęciu łazienki lampy włączone, plafon 3800 K / 35 W i ekspozycja 0.0 (po renderze przywrócone 2700 K / 50 W i 0.6) — koszt: łazienka w filmie chłodniejsza niż w renderach wieczornych.
Tour: complete (rendery/tour_mieszkanie.mp4, 960x540, 24 fps, 29.9 s, 361 klatek Cycles + minterpolate)
Task 12: Ruling: 7 kamer pokojowych (Kam_jadalnia_ref, Kam_kuchnia, Kam_salon_kanapa, Kam_salon_tv, Kam_przedpokoj, Kam_sypialnia_lozko, Kam_biuro_mapa) dzień+wieczór, Kam_lazienka tylko wieczór (brak okna), Kam_gora + Kam_iso_balkony tylko dzień bez stropu — razem 17 renderów zamiast 8×2 — koszt: brak dziennego ujęcia łazienki.
Task 12: Ruling: bl.py timeout gniazda z BL_TIMEOUT (domyślnie 120 s) — render 1200×1600 / 128 próbek trwa >120 s — koszt: brak.
Zmiany usera (04.12 wieczór): biurka obok siebie przy ścianie zach.; półki kuchenne bez wsporników; zabudowa kuchni do sufitu + lodówka w słupku; bez cegły; siedzisko przy drzwiach zamiast maskownicy; półka z rzutnikiem wyżej (1,60); biuro: szafa pełna we wnęce + regał na całą ścianę; łazienka: szafka zamknięta, półki przy umywalce, trawertyn 60x120 zamiast cegiełki; styl wg folderu design/ (orzech, zielone kafle, lamele za TV, bouclé, zielony fotel, plakaty); galeria zdjęć zamiast filmu.
Ruling: kanapa NIE przed grzejnikiem — po odsunięciu od grzejnika (min. 5 cm) odległość od TV spada z 1,57 do 1,38 m (< 1,5 m dla 55"), a oparcie zasłania ~27% grzejnika — koszt: brak symetrii, do decyzji usera.
Ruling: strefa przejścia biuro_wejscie x0 3,95→4,20 — regał na całą ścianę płd.; przejście od drzwi zostaje 0,95 m — koszt: brak.
Ruling: szafa we wnęce biura i regał na wymiar (wnęka 96,9 cm, PAX 100 się nie mieści); siedzisko w przedpokoju też u stolarza — koszt: wycena orientacyjna 4100 zł.
Ruling: budżet po zmianach stylu 52 350 zł > 50k → blaty KARLBY → EKBACKEN imitacja marmuru (jak w inspiracji), pufa usunięta (zastąpiona siedziskiem), lamele 1200 zł → 49 621 zł — koszt: rezerwa tylko 379 zł.
Ruling: fronty kuchni orzech — IKEA nie ma orzecha (VOXTORP tylko dąb) → fronty na wymiar do METOD — koszt: cena orientacyjna.
Ruling: łazienka w galerii: plafon 30 W / 3500 K, ekspozycja -0.6 (2700 K na beżu dawało pomarańczowy obraz) — koszt: łazienka chłodniejsza niż reszta.
Ruling: galeria 1200x1600, Cycles 64 próbki + denoise (zamiast 128) — 26 zdjęć ~45 min zamiast ~80 — koszt: minimalnie więcej szumu w ciemnych rogach.

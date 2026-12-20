# Mieszkanie 2.C9.07 – wymiary rzeczywiste (pomiar 12.2026)

Źródło: odręczne szkice z pomiaru (SP1, Ł1, P1, P2, S2) przeniesione do modelu `projekt/v2/mieszkanie_v2.blend`.
Dane liczbowe (jedno źródło prawdy dla wszystkich skryptów): `projekt/v2/wymiary.py`.
Rendery: `rendery/v2/wymiary/` – rzut `00_rzut_wymiary.png`, 19 widoków ścian `elewacja_*.png`, 6 widoków 3D `3D_*.png`.

Układ współrzędnych w modelu: x – na wschód (0 = wewnętrzne lico ściany zach. sypialni), y – na północ, w stronę balkonów (0 = lico ściany wejściowej), wysokość od posadzki. W tabelach podano centymetry.

## 1. Wymiary pomieszczeń

| Pomieszczenie | Wymiary wewnętrzne | Pole | Uwagi |
|---|---|---|---|
| Łazienka | 174 × 310 | 5,39 m² | |
| Sypialnia | 309 × 382 | 11,80 m² | |
| Biuro | 197 × 381 + wnęka 95 × 67 | 8,06 m² | filar 69 × 15 w narożniku pn.-wsch. |
| Przedpokój | 322 × 310 (minus szacht 55 × 65 i występ 151 × 68) | 8,60 m² | otwarty na kuchnię |
| Salon z aneksem | 258 × 704 (minus szacht 80 × 65) | 17,64 m² | szerokość 258, nie 257 |
| **Razem** | | **51,50 m²** | deweloper: 51,74 m² (różnica 0,5 %) |

Wysokość wszystkich pomieszczeń: **256,6 cm** (stary model miał błędnie 264).

## 2. Łańcuchy wymiarów

- Ściana wejściowa (od zach.): łazienka 174 | ścianka 10 | szacht 55 | 147 | drzwi wejściowe 106 | 192 | szacht kuchni 80. Od przedpokoju do narożnika wsch. razem 580.
- Ściana balkonowa (od zach.):
  - sypialnia: 70 | grzejnik 71 | 23 | drzwi 94 | 51, razem 309
  - biuro: 7 | okno 86 | 35 | 69 (filar), razem 197
  - salon: 74 | drzwi 156 | 28, razem 258
- Ściana wsch. salonu: 637 + szacht 65 (razem 704 do ściany balkonowej). Grzejnik kończy się 160 cm od narożnika pn.
- Przedpokój:
  - ściana pn. (do sypialni): 7 | drzwi 91 | 73, razem 171
  - wnęka biura: 95 × 67
  - drzwi do biura w ścianie salonu: 92 od ściany pd. wnęki, otwór 91
- Drzwi wewnętrzne: otwory 91–92 cm, wysokość 205. Drzwi wejściowe: otwór 106 × 210. Drzwi balkonowe: wysokość 220.

## 3. Rozbieżności między kartkami i przyjęte wartości

| Miejsce | Kartka A | Kartka B | Przyjęto | Powód |
|---|---|---|---|---|
| Ściana pn. przedpokoju | 8 / 92 / 73 (SP1) | 7 / 91 / 73 (S2) | 7 / 91 / 73 | suma zgodna z rzutem |
| Ściana wejściowa przy drzwiach | 147 / 192 (SP1) | 145 / 193 (S2) | 147 / 192 | bilans szerokości 784 |
| Długość łazienki | 310 | 311 | 310 | pozostałe łańcuchy |
| Wartość na SP1 czytana jako „182” | – | – | 192 | wynika z sumy 580 |
| Drzwi wejściowe | 100 | 106 | 106 | otwór w murze z ościeżnicą |
| Ścianki działowe | – | – | 10 cm | bilansuje szerokość 784 i zgadza się z planem dewelopera |

## 4. Instalacje (wartość „h” to wysokość nad posadzką)

Kody punktów są takie same jak na rzucie i widokach ścian.

**Łazienka**
- **Ściana 1 (zach.)**
  - L1 – gniazdko 15 od ściany pd.
  - L2 – gniazdko 150 od ściany pd., h 140
  - L3 – wypust światła nad lustro, h 195
  - L4 – woda do umywalki: oś 180, h 55, rozstaw 15
  - L5 – odpływ umywalki, h 45
  - L6 – woda do prysznica: 40 od ściany pn., h 80
- **Posadzka**: L7 – odpływ prysznica 50/50 od narożnika pn.-zach.
- **Ściana 2 (pd.)**
  - L8 – podejścia wody 67 i 67+47 od ściany drzwiowej, h 60
  - L9 – odpływ pralki 55 od ściany zach., h 15
  - grzejnik-drabinka 50 × 120, dół na h 116
- **Ściana 3 (wsch., z drzwiami)**
  - L10 – odpływ WC przy narożniku pd.
  - L11 – kratka wentylacyjna 40 od narożnika, 20 pod sufitem

**Sypialnia**
- S1 – gniazdko przy łóżku na ścianie zach., 120 od ściany pd., h 35
- S2 i S3 – włącznik i gniazdko przy drzwiach
- grzejnik 71 × 60 pod oknem

**Biuro**
- B1 i B2 – włącznik i gniazdko przy drzwiach
- B3 – gniazdko na ścianie zach., 183 od ściany pd.
- B4 – gniazdko wysoko przy oknie, h 220
- grzejnik na ścianie zach.

**Przedpokój**
- P1 – domofon 63 od narożnika, h 160
- P2 – włącznik przy drzwiach wejściowych
- P3 i P4 – skrzynki (rozdzielnica / smart home, teletechniczna) na ścianie wejściowej, 76 od szachtu

**Kuchnia / salon**
- K1 i K2 – woda i odpływ zlewu, 28 od szachtu, h 60 / 48
- K3 – gniazdko zmywarki, 54 od szachtu
- K4 – gniazdko 45 od drzwi wejściowych, h 110
- K5 – gniazdko nad blatem na ścianie wsch., 150 od szachtu, h 113
- K6 – gniazdko okapu, 64 od szachtu, 45 pod sufitem
- K7 – wentylacja na licu szachtu kuchni, 15 od sufitu
- K8 – gniazdko pod klimatyzację przy narożniku pn.-wsch., h 215
- K9 – puszka TV na ścianie zach., 115 od drzwi biura, h 35
- K10 – włącznik salonu
- grzejnik 100 × 60 na ścianie wsch.

## 5. Do potwierdzenia przed zamówieniem mebli na wymiar

Te wartości przyjęto z rysunku lub z typowych wysokości montażu, a nie z taśmy:
1. Wysokości punktów oznaczonych na widokach jako „h ≈”: gniazdka L1, S2/S3, B1–B3, K1–K4 i K9.
2. Długości grzejników w salonie (100) i biurze (50). Pomierzono tylko położenie końca grzejnika w salonie.
3. Dokładne położenie odpływu WC (L10) – przyjęto 20 cm od narożnika pd.-wsch.
4. Kierunki otwierania drzwi:
   - wejściowe – zawias od wsch., bo włącznik jest od zach.
   - łazienka – zawias od pn.
   - sypialnia – zawias od zach.
   - biuro – zawias od pd.
5. Skrzynki P3 i P4 – wymiary odczytane ze skali szkicu.
6. Gniazdko K8 i otwór pod klimatyzację – położenie z rysunku.

Pomiar kontrolny laserem tych punktów zajmie ok. 15 minut. Warto go zrobić przed zamówieniem kuchni i szaf.

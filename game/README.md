# Visual Novel Asset-Ausstattung (Ren'Py)

Diese Sammlung enthält eine vollständige, rechtmäßig nutzbare Grafik- und Audio-Ausstattung im modernen japanischen Anime-Visual-Novel-Stil für das Ren'Py-Projekt unter `test/game/`.

---

## 1. Quellen & Lizenzen (Credits)

Alle verwendeten Assets sind kostenlos für nicht-kommerzielle und kommerzielle Visual-Novel-Projekte nutzbar (unter Einhaltung der jeweiligen Bedingungen):

### Charakter-Sprites, Romance-CGs & Anime-Hintergründe (NoranekoGames)
- **Creator:** NoranekoGames (`@NoranekoGames`)
- **Quellen:**
  - Hana (Newstyle): https://noranekogames.itch.io/hana-newstyle-free-character-sprite
  - Sora (Newstyle): https://noranekogames.itch.io/sora-newstyle-free-to-use-sprite
  - Miki (Newstyle): https://noranekogames.itch.io/mikinewstyle
  - Sumi (Newstyle): https://noranekogames.itch.io/suminewstyle
  - Rin (CG #1): https://noranekogames.itch.io/rin
  - Anime Backgrounds (Pack 1–3 & Shrine Pack): https://noranekogames.itch.io/yumebackground
- **Lizenz / Bedingungen:**
  - Kostenlos für nicht-kommerzielle und kommerzielle Spiele nutzbar (handgezeichnet, *No generative AI*).
  - **Attribution erforderlich:** Credit als `"Noraneko Games"` in den In-Game-Credits, in einer begleitenden README oder auf der Projektseite.
  - Modifikationen sind erlaubt; Weiterverkauf als eigenständiges Asset-Paket oder Nutzung für AI-Training ist untersagt.

### Schul-, Dachterrassen- & Alltagshintergründe (Potat0Master)
- **Creator:** Potat0Master
- **Quellen:**
  - School Mini Pack 1: https://potat0master.itch.io/free-visual-novel-backgrounds-school-mini-pack-1
  - School Mini Pack 2: https://potat0master.itch.io/free-visual-novel-backgrounds-school-mini-pack-2
  - Mini Pack 1 (Rooftop, Coffee Shop, Wooden Bridgeway): https://potat0master.itch.io/free-visual-novel-backgrounds-mini-pack-1
- **Lizenz / Bedingungen:**
  - Royalty-Free für persönliche und kommerzielle Projekte (Credit für `"Potat0Master"` empfohlen).
  - Kein eigenständiger Weiterverkauf/Redistribution der Rohdateien.

### Japanische & Piano-Hintergrundmusik (PeriTune)
- **Creator:** PeriTune (Sei Mutsuki)
- **Quelle:** https://peritune.com/
- **Lizenz:** **Creative Commons Attribution 4.0 International (CC BY 4.0)**
- **Bedingung:** Credit erforderlich, z. B. `"Music: PeriTune (https://peritune.com/)"` in den Credits/README.

### Atmosphärische & UI-Soundeffekte (Taira Komori)
- **Creator:** Taira Komori
- **Quelle:** https://taira-komori.net/freesounden.html
- **Lizenz:** Kostenlos für private und kommerzielle Nutzung (Attribution optional, z. B. `"SFX: Taira Komori"`).

---

## 2. Ordnerstruktur & Dateiübersicht

```text
game/
├── images/
│   ├── sprites/          # 84 moderne Anime-Sprites (4 weibliche Charaktere)
│   │   ├── hana/         # 24 PNGs (uniform/: 12, casual/: 12)
│   │   ├── sora/         # 24 PNGs (uniform/: 12, casual/: 12)
│   │   ├── miki/         # 24 PNGs (uniform/: 12, casual/: 12)
│   │   └── sumi/         # 12 PNGs (uniform/: 12)
│   ├── backgrounds/      # 168 Hintergründe (PNG & 1080p WebP)
│   │   ├── school/       # 101 Dateien (Classroom, Hallway, Rooftop, Gate, Club, Music/Art Room, Pool, Cafeteria)
│   │   ├── streets_city/ # 38 Dateien (Spring/Summer/Autumn Streets, Backstreets, City, Bus Stop, Train)
│   │   └── romantic_date/# 29 Dateien (Shrine Spring/Summer, Coffee Shop, Wooden Bridgeway, Restaurant, Bedroom, Livingroom)
│   └── cg/               # 19 Event-/Romance-CG-Illustrationen (PNG)
│       ├── hana/         # 3 Dateien (Hana_MaidCG_Smile/Open/Frown.png)
│       ├── miki/         # 4 Dateien (Miki_CG_Smile/Smile_Blush/Frown/Frown_Blush.png)
│       ├── rin/          # 6 Dateien (CG_Cafe_Rin_Smile/Open/Frown + _Blush.png)
│       └── sumi/         # 6 Dateien (Sumi_CG_Winter_Smile/Open/Frown + _Blush.png)
└── audio/
    ├── bgm/              # 12 japanische & Piano-BGM-Tracks (.ogg, loopfähig)
    └── sfx/              # 66 Soundeffekte (.mp3)
        ├── ui/           # 8 UI-Auswahltöne (select01..08.mp3)
        ├── daily/        # 34 Alltags-/Schul-SFX (Chimes, Türen, Fenster, Schritte)
        └── ambience/     # 24 Atmosphäre-SFX (Regen, Gewitter, Wind, Feuerwerk, Herzschlag)
```

---

## 3. Detaillierte Inhaltsliste

### Charakter-Sprites (`images/sprites/`)
Jeder Charakter besitzt ein einheitliches Set an Gesichtsausdrücken (`Smile`, `Open`, `Frown`, jeweils mit `_Blush` sowie `EyesClosed`-Varianten):
- **Hana (`hana/uniform/`, `hana/casual/`):** 12 Summer-Sera-Uniform-Sprites + 12 Casual-Sprites
- **Sora (`sora/uniform/`, `sora/casual/`):** 12 Winter-Uniform-Sprites + 12 Casual-Sprites
- **Miki (`miki/uniform/`, `miki/casual/`):** 12 Blazer-Uniform-Sprites + 12 Casual-Sprites
- **Sumi (`sumi/uniform/`):** 12 Winter-Uniform-Sprites

### Hintergründe (`images/backgrounds/`)
- **Schule (`school/`):**
  - Klassenzimmer (`Classroom_Day.png`, `smp_classroom1_*`, `smp_classroom2_*` in Day/Evening/Night)
  - Flure & Treppen (`School_Hallway_Day.png`, `smp_hallway*`, `smp_stairs1*` in Day/Evening/Night)
  - Dachterrasse (`rooftop_area_day1/2`, `evening1/2`, `night1*`, `smp_roof*`)
  - Schultor, Clubräume, Mensa, Musikraum, Kunstraum, Schwimmbad (`smp_front*`, `smp_club1*`, `Cafeteria_Day.png`, `smp2_mr_*`, `smp2_ar_*`, `smp2_sp1_*`)
- **Straßen & Stadt (`streets_city/`):**
  - Japanische Wohnstraßen & Gassen in Frühling, Sommer, Herbst (`Street_*`, `Backstreet_Spring_*`)
  - Stadtansichten (`City_Morning/Afternoon/Night/Raining.png`)
  - Bushaltestelle, Zugfahrt & Apartment (`BusStop_Spring_*`, `Train_*`, `Apartment_Exterior*`)
- **Romantische & Date-Szenen (`romantic_date/`):**
  - Japanischer Schrein (`Shrine_Spring_*`, `Shrine_Summer_Day/Evening/Night.png`)
  - Café & Holzbrücke (`coffee_shop_*`, `wooden_bridgeway_*`)
  - Restaurant, Schlafzimmer & Wohnzimmer (`Restaurant_*`, `Bedroom_*`, `Livingroom_*`)

### Romance- & Event-CGs (`images/cg/`)
- `hana/`: `Hana_MaidCG_Frown.png`, `Hana_MaidCG_Open.png`, `Hana_MaidCG_Smile.png`
- `miki/`: `Miki_CG_Frown.png`, `Miki_CG_Frown_Blush.png`, `Miki_CG_Smile.png`, `Miki_CG_Smile_Blush.png`
- `rin/`: `CG_Cafe_Rin_Frown.png`, `CG_Cafe_Rin_Frown_Blush.png`, `CG_Cafe_Rin_Open.png`, `CG_Cafe_Rin_Open_Blush.png`, `CG_Cafe_Rin_Smile.png`, `CG_Cafe_Rin_Smile_Blush.png`
- `sumi/`: `Sumi_CG_Winter_Frown.png`, `Sumi_CG_Winter_Frown_Blush.png`, `Sumi_CG_Winter_Open.png`, `Sumi_CG_Winter_Open_Blush.png`, `Sumi_CG_Winter_Smile.png`, `Sumi_CG_Winter_Smile_Blush.png`

### Hintergrundmusik (`audio/bgm/`)
Alle Tracks liegen im Ren'Py-optimierten `.ogg`-Format vor:
- `PerituneMaterial_Hanagoyomi.ogg` (Japanisch / Piano & Koto)
- `PerituneMaterial_Hanagoyomi2.ogg` & `PerituneMaterial_Hanagoyomi2_Piano.ogg`
- `PerituneMaterial_Sakuya4.ogg` (Kirschblüten / Japanisch-melodisch)
- `PerituneMaterial_Memories_loop.ogg` (Nostalgisches Piano & Streicher, Loop)
- `PerituneMaterial_Memories6_loop.ogg` & `PerituneMaterial_Memories6_Piano_loop.ogg`
- `PerituneMaterial_Gentle Theme_Piano.ogg`, `_MusicBox.ogg`, `_Guitar.ogg`
- `PerituneMaterial_Breeze_loop.ogg` & `PerituneMaterial_Soft_Day_loop.ogg`

### Soundeffekte (`audio/sfx/`)
- `ui/`: `select01.mp3` – `select08.mp3`
- `daily/`: `door_chime0..3.mp3`, `door_bell.mp3`, `bright_bell1.mp3`, `curtain_window_morning.mp3`, `curtain_window_night.mp3`, `large_glass_window_O/C.mp3`, `small_window_O/C.mp3`, `knocking_a_wooden_door1..2.mp3`, `knocking_an_iron_door1..5.mp3`, `locking_a_wooden_door1.mp3`, `running_in_a_hall.mp3`, `walking_in_a_house1.mp3`, `small_footsteps.mp3`, u. a.
- `ambience/`: `raining.mp3`, `hearing_rain1..4.mp3`, `rain_thunder1..2.mp3`, `storm_and_window1..2.mp3`, `wind_at_night1..2.mp3`, `wind_and_trees1..2.mp3`, `firework1..2.mp3`, `fireworks1..2.mp3`, `fireworks_festival1..3.mp3`, `heartbeats.mp3`

---

## 4. Hinweis zur Einbindung in Ren'Py

Ren'Py erkennt Dateien in `game/images/` und `game/audio/` automatisch. Beispiel für `characters.rpy` / `script.rpy`:

```renpy
image hana smile = "images/sprites/hana/uniform/Hana_SummerSera_Smile.png"
image bg classroom = "images/backgrounds/school/Classroom_Day.png"
image bg rooftop = "images/backgrounds/school/rooftop_area_day1.webp"
image cg miki = "images/cg/miki/Miki_CG_Smile_Blush.png"

play music "audio/bgm/PerituneMaterial_Hanagoyomi2_Piano.ogg" fadein 1.5
play sound "audio/sfx/daily/door_chime1.mp3"
```

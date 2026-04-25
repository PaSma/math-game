# Matematická Hra - Dokumentace

Interaktivní eduační hra na zlepšování matematických dovedností s dynamickým herním systémem padajících příkladů.

## 📚 Původ a Historie

Tato hra je moderní reimplementací legendární české utility z éry domácích počítačů. V 80. a 90. letech 20. století vzniklo v Česku nepřeberné množství jednoduchých vzdělávacích programů, často nazývaných prostě "Matematika" (nebo `MAT.EXE`, `MATIKA.EXE`). Tyto programy byly velmi často psány nadšenci a učiteli v Pascalu či BASICu, především v Turbo Pascalu (verze 5.5–6.0).

### Původní technické řešení

Původní verze využívala **Text Mode 03h** – textový režim s rozlišením 80×25 znaků. Toto řešení nebylo jen estetické – bylo to praktické. Grafické režimy té doby (CGA/EGA/VGA) vyžadovaly značné množství paměti a procesorového času. Textový režim byl naopak velmi efektivní: program posílal do videopaměti pouze kódy znaků, ne jednotlivé pixely. Díky tomu běžely tyto aplikace bleskově i na starých procesorech 8086/8086.

### Původní vizuál a hratelnost

Obrazovka byla rozdělena do 3–4 sloupců oddělených dvojitými liniemi (`║`). Shora "skákaly" jednoduché rámečky z ASCII znaků (kombinace `╔`, `═`, `╗`, `╚`) obsahující matematické příklady (např. `4 * 4`, `2 + 5`). Hráč musel stihnout napsat výsledek, než příklad dojel dolů. Pokud se nestihlo, příklad "dopadl" na dno obrazovky a hráč si připsal chybu nebo ztratil život. Viz původní vizuál:

```
COL 1       COL 2       COL 3
    ╔═══════╗               
    ║ 4 * 4 ║               ╔═══════╗
    ╚═══════╝               ║ 9 - 3 ║
                            ╚═══════╝
               ╔═══════╗
               ║ 2 + 5 ║
               ╚═══════╝
═════════════════════════════════════════
Skóre: 00125   Chyby: 1   Rychlost: 4
```

### Zdrojové kódy

Zdrojové kódy těchto programů se hledají těžko. Autoři – často učitelé či nadšenci – si je nechávali pro sebe nebo se šířily pouze ve zkompilované podobě (`.EXE`). Mnoho z nich se s časem ztratilo. Tato moderní verze se je snaží oživit a přinést na současné platformy.

## 🎮 Instalace

### Předpoklady
- Python 3.9+
- pip

### Kroky
```bash
# Vytvoření virtuálního prostředí
python3 -m venv .venv

# Aktivace (macOS/Linux)
source .venv/bin/activate

# Aktivace (Windows)
.venv\Scripts\activate

# Instalace závislostí
pip install -r requirements.txt
```

## 🚀 Spuštění

```bash
source .venv/bin/activate  # nebo .venv\Scripts\activate na Windows
python matgame.py
```

## 📋 Jak hrát

### Menu
1. **Výběr obtížnosti**: Navigace pomocí ↑/↓, Enter pro potvrzení
2. **Dostupné úrovně**:
   - Sčítání do 20
   - Sčítání do 99
   - Odečítání do 20
   - Malá násobila - násobení (do 10)
   - Malá násobila - dělení (do 10)
   - Velká násobila - násobení (do 12)
   - Velká násobila - dělení (do 12)
   - Mix všech možností

### Hra
- **Příklady padají** z horní části obrazovky v 6 sloupcích
- **Zadání odpovědi**: Napište číslo a stiskněte Enter
- **Správná odpověď**: +10 bodů, hra se zrychluje
- **Chyba**: Příklad se přidá pod čáru v daném sloupci
- **Game Over**: Když se v některém sloupci nasbírá 4 chybné příklady

### Skóre
- **Top bar**: Zobrazuje aktuální skóre a highscore v kategorii
- **Highscores**: Ukládají se s jménem hráče v `high_scores.json`
- **Nové maximum**: Zadejte své jméno pro uložení nového rekordu

## ⌨️ Klávesnice

| Klávesa | Akce |
|---------|------|
| ↑/↓ | Navigace v menu |
| Enter | Potvrzení/odpověď |
| Backspace | Smazání znaku |
| R | Nová hra (po konci) |
| Q | Konec (v menu nebo po konci) |

## 📊 Highscores

- Uloženy v souboru `high_scores.json`
- Formát: `{"Kategorie": {"score": 100, "player": "Jméno"}}`
- Automaticky se načítají a zobrazují v menu
- Nový hráč je vyzván k zadání jména při překonání rekordu

## 🎨 Technologie

- **Pygame**: Grafika a správa okna
- **Python 3**: Logika hry
- **JSON**: Ukládání dat

## 💾 Soubory

```
matgame.py              # Hlavní soubor hry
high_scores.json        # Uložená highscores (vytváří se automaticky)
matgame.md             # Tato dokumentace
requirements.txt       # Závislosti
```

## ⚙️ Systémové požadavky

- **OS**: macOS, Windows 11, Linux
- **Rozlišení**: 900x700 pixelů (minimálně)
- **Python**: 3.9+

## 🐛 Řešení problémů

### Hra se nespouští
```bash
# Zkontrolujte instalaci
python -m pygame --version

# Případně přeinstalujte
pip install --upgrade pygame
```

### Highscores se neukazují
- Odstraňte `high_scores.json` a spusťte znovu
- Hra vytvoří nový soubor automaticky

## 📝 Poznámky

- Hra je plně funkční na Windows 11, macOS i Linuxu
- Všechny texty jsou v češtině
- Hra si pamatuje nejlepší výkony v každé kategorii
- Žádné vnější závislosti kromě Pygame

---

**Verze**: 1.0  
**Poslední aktualizace**: Duben 2026

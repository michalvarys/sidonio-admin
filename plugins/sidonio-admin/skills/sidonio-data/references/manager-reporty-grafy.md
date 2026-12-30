# Reporty: grafy

Graf je druhé zobrazení **Analýzy objednávek** v sekci **Reporty**. Ukazuje stejná data jako kontingenční tabulka, jen obrazem. Hodí se, když potřebujete na první pohled vidět trend, sezónnost nebo podíl jednotlivých kategorií.

Graf otevřete ikonou grafu vpravo nahoře. Ikonou tabulky se vrátíte do pivotu.

## Ovládání

| Tlačítko | Co udělá |
|----------|----------|
| **Měřítka** | Které číslo graf zobrazuje |
| **Sloupcový graf** | Sloupce, vhodné pro srovnání období nebo kategorií |
| **Čárový graf** | Křivka, vhodná pro vývoj v čase |
| **Koláčový graf** | Podíly na celku |
| **Skládaný** | Skupiny se skládají na sebe do jednoho sloupce |
| **Kumulativní** | Jen u čárového grafu, hodnoty se postupně sčítají |
| **Klesající** / **Vzestupně** | Seřadí sloupce podle hodnoty |

Najetím myší na sloupec, bod nebo výseč zobrazíte přesnou hodnotu. Kliknutím na položku v legendě ji z grafu skryjete nebo znovu zobrazíte.

## Co graf zobrazuje: měřítko

Tlačítkem **Měřítka** zvolíte jedno číslo, které graf vykresluje, například Celková cena, Objednávka nebo Množství produktů.

Význam jednotlivých měřítek je popsaný v návodu na pivot.

## Podle čeho graf dělí data: seskupení

Skupiny se nastavují v panelu, který otevřete šipkou vpravo ve vyhledávacím poli. V části **Seskupit podle** vyberte pole.

Aktivní seskupení je vidět jako štítek ve vyhledávacím poli. Křížkem ho zrušíte.

### Jedna úroveň: vývoj po měsících

Zvolte **Datum objednání → Měsíc**. Každý sloupec je jeden měsíc.

### Dvě úrovně: měsíce rozdělené podle kategorií

Přidejte druhé seskupení, například **Kategorie prodejních míst**. Štítek ukáže **Datum objednání: Měsíc > Kategorie prodejních míst** a každý sloupec se rozdělí barevně podle kategorií menu.

První seskupení určuje osu X, druhé barvy. Šedá čára **Celkem** spojuje součty jednotlivých měsíců.

Na pořadí záleží. **Měsíc > Kategorie** ukáže vývoj v čase rozdělený podle kategorií. **Kategorie > Měsíc** ukáže kategorie vedle sebe a v každé barevně měsíce.

## Skládaný, nebo vedle sebe

Tlačítko **Skládaný** přepíná mezi dvěma pohledy na stejná data.

| Zobrazení | Kdy ho použít |
|-----------|---------------|
| **Skládaný** (zapnuto) | Zajímá vás celkový součet a složení |
| **Vedle sebe** (vypnuto) | Chcete porovnat jednotlivé kategorie mezi sebou |

## Čárový graf: trend v čase

Tlačítkem **Čárový graf** přepnete na křivky. Každá kategorie má svou barvu.

### Kumulativní součet

U čárového grafu se objeví tlačítko **Kumulativní**. Hodnoty se pak postupně sčítají, takže křivka ukazuje, kolik jste utržili od začátku období do daného měsíce.

Podle sklonu křivky poznáte, jak rychle tržby rostou. Strmá část znamená silné období, plochá slabé.

## Koláčový graf: podíly

Koláčový graf ukazuje, jakou částí se jednotlivé skupiny podílejí na celku. Použijte jedno seskupení, například **Kategorie prodejních míst** nebo **Platební metoda**.

Koláčový graf se hodí jen pro jedno seskupení a nezobrazí záporné hodnoty. Pro vývoj v čase použijte sloupcový nebo čárový graf.

## Řazení

Tlačítka **Klesající** a **Vzestupně** seřadí sloupce podle hodnoty, ne podle názvu nebo data. Hodí se pro žebříčky, například nejprodávanější kategorie.

Opětovným kliknutím na aktivní tlačítko řazení vypnete.

## Porovnání s předchozím obdobím

1. V panelu v části **Filtry** vyberte období, například **Datum objednání → září**.
2. Objeví se část **Porovnání**. Zvolte **Předchozí období** nebo **Minulý rok**.

Graf ukáže zvolené období a období, se kterým se srovnává, dvěma barvami vedle sebe.

| Porovnání | S čím se srovnává |
|-----------|-------------------|
| **Předchozí období** | Září se zářím → se srpnem, třetí kvartál → s druhým |
| **Minulý rok** | Stejné období o rok dříve |

Porovnání funguje i v pivotu, kde přidá sloupce s rozdílem.

## Uložení grafu

Hotový graf si uložte v části **Oblíbené → Uložit aktuální filtr**. Uloží se typ grafu, měřítko, seskupení i filtry. Postup je stejný jako u pivotu.

## Který graf na kterou otázku

| Otázka | Typ grafu | Seskupení | Měřítko |
|--------|-----------|-----------|---------|
| Jak se vyvíjejí tržby? | Čárový | Datum objednání → Měsíc | Celková cena |
| Kolik jsme utržili od začátku roku? | Čárový, Kumulativní | Datum objednání → Měsíc | Celková cena |
| Které kategorie táhnou tržby v jednotlivých měsících? | Sloupcový, Skládaný | Měsíc > Kategorie prodejních míst | Celková cena |
| Jaký podíl mají jednotlivé kategorie? | Koláčový | Kategorie prodejních míst | Celková cena |
| Čím zákazníci platí? | Koláčový | Platební metoda | Celková cena |
| Které produkty se prodávají nejvíc? | Sloupcový, Klesající | Produkt | Množství produktů |
| Je letošní září lepší než loňské? | Sloupcový | filtr září + porovnání Minulý rok | Celková cena |
| Jak si vedou pobočky? | Sloupcový, vedle sebe | Měsíc > Prodejní místa | Celková cena |

## Časté potíže

### Graf má jen jeden nebo dva sloupce s názvy „All" a „All / Saleable"
Report je ve výchozím stavu seskupený podle interní produktové kategorie. V panelu **Seskupit podle** zvolte jiné pole, například **Datum objednání → Měsíc** nebo **Kategorie prodejních míst**.

### V grafu je příliš mnoho barev
Zrušte druhé seskupení, nebo skryjte málo významné položky kliknutím na ně v legendě.

### Graf je prázdný
Zkontrolujte filtr období ve vyhledávacím poli. Ve zvoleném období nemusí být žádné objednávky.

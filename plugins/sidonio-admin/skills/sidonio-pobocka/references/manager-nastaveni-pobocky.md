# Nastavení pobočky

Sekce **Nastavení pobočky** obsahuje základní nastavení rozdělené do šesti záložek: Zaměstnanci, Kasa, Doručení, Platby web, Kuchyňský filtr a Zákazníci.

Název pobočky zde změnit nejde a pobočky tu nelze zakládat ani mazat.

## Zaměstnanci

Záložka určuje, kdo má na pobočce jakou roli. Podle role se uživateli zobrazují tlačítka na přehledu poboček a funkce v pokladně.

| Skupina | Role | Co smí |
|---------|------|--------|
| **Vedení** | Manažeři | Vše včetně nastavení pobočky, storna plateb, refundací a přepínačů příjmu objednávek |
| **Obsluha** | Pokladní | Pokladna a seznam objednávek |
| **Kuchyně** | Kuchaři | Obrazovka kuchyně |
| **Rozvoz** | Řidiči | Obrazovka rozvozu, přiřazování objednávek a mobilní aplikace řidiče |

Uživatele přidáte kliknutím do pole a výběrem ze seznamu, odeberete křížkem u jeho jména. Jeden uživatel může mít více rolí.

Řidič, který není ve skupině **Řidiči**, si nemůže přiřadit objednávku a neobjeví se v seznamu řidičů v záhlaví obrazovek.

## Kasa

| Nastavení | Popis |
|-----------|-------|
| **Dostupné kategorie v POS** | Kategorie produktů, které pokladna nabízí |
| **Výchozí hotovost při otevření** | Počáteční stav hotovosti nové směny |
| **Skrýt detaily uzávěrky pro ne-manažery** | Pokladní bez manažerské role při zavírání kasy neuvidí detaily uzávěrky ani tisk |
| **Logo na účtence** | Logo tištěné na účtence |
| **Měny na účtence** | Další měna, ve které se na účtence uvede částka, například EUR |
| **Vlastní záhlaví a zápatí** | Text hlavičky a zápatí účtenky, velikost a tloušťka písma, kurzíva |

Hlavičku a zápatí účtenky mohou měnit jen správci systému. Pokud vám uložení nejde, obraťte se na podporu.

### Mobilní aplikace pobočky

Část **Mobilní aplikace** nastavuje telefon pobočky, který hlásí příchozí hovory do pokladny.

| Nastavení | Popis |
|-----------|-------|
| **Povolit notifikace hovorů** | Zapne upozornění na příchozí hovory v pokladně |
| **Timeout notifikace (s)** | Za kolik sekund se okno hovoru samo zavře |
| **Contact Phone** | Telefonní číslo pobočky |
| **Auto SMS při zmeškaných hovorech** | Zmeškanému volajícímu se automaticky pošle SMS |

Tlačítko **„Vygenerovat nový klíč"** zneplatní dosavadní klíč. Telefon pobočky pak bude potřeba spárovat znovu. Klíč nikomu neposílejte.

## Doručení {#doruceni}

| Nastavení | Popis |
|-----------|-------|
| **Čas vyzvednutí (min)** | Výchozí doba přípravy osobního odběru |
| **Čas doručení (min)** | Výchozí doba doručení rozvozu |
| **Platební metody pro řidiče** | Metody, které řidič nabídne v mobilní aplikaci při placení u zákazníka |
| **Rychlé SMS šablony** | SMS šablony, které má řidič v aplikaci k dispozici |

Výchozí časy se použijí při otevření nové směny. Během směny je pokladní mění v nastavení relace.

Pokud řidiči nemají platební terminál, nechte v platebních metodách pro řidiče jen hotovost.

## Platby web

Platební metody, které se zákazníkům nabízejí při objednávce na webu a v aplikaci.

| Sloupec | Popis |
|---------|-------|
| **Název** | Název zobrazený zákazníkovi |
| **Platební metoda** | Navázaná platební metoda pokladny |
| **Dostupnost** | Vyzvednutí i rozvoz, Pouze vyzvednutí, nebo Pouze rozvoz |
| **Emoji ikona** | Ikona u metody |
| **Typ a výše poplatku** | Přebírá se z navázané platební metody, zde se nemění |
| **Aktivní** | Vypnutá metoda se zákazníkům nenabízí |

Novou metodu přidáte tlačítkem **„Přidat položku"**.

Dostupností lze například vypnout platbu kartou pro rozvoz, když řidič nemá terminál.

## Kuchyňský filtr

Určuje, které položky se zobrazují na obrazovce kuchyně.

| Nastavení | Popis |
|-----------|-------|
| **Povolené POS kategorie** | Kategorie, jejichž produkty se v kuchyni připravují |
| **Povolené produkty** | Jednotlivé produkty navíc |

Produkty mimo filtr, typicky nápoje nebo dipy, se v kuchyni nezobrazují. Objednávka, která neobsahuje žádnou kuchyňskou položku, kuchyň přeskočí a jde rovnou k výdeji.

## Zákazníci

### Štítky zákazníků

**Povolené štítky zákazníků** jsou štítky, které může personál přiřadit zákazníkovi, například „Nedoručené" nebo „Nevyzvednul si pizzu". Štítek je pak vidět na kartě objednávky a upozorní obsluhu na problémového zákazníka.

### Věrnostní systém

| Nastavení | Popis |
|-----------|-------|
| **Povolit věrnostní body** | Zapne sbírání bodů na pobočce |
| **Konfigurace věrnostního systému** | Pravidla, podle kterých se body počítají |
| **Aktuální sazba (%)** | Kolik procent z hodnoty objednávky zákazník právě získává v bodech (jen pro čtení) |
| **eWallet program** | Peněženka, do které se body pobočky připisují (jen pro čtení) |
| **Časové výjimky sazby** | Dny a hodiny, kdy platí jiná sazba, například zvýhodněné hodiny |

Zákazník body uplatní na pokladně přes **Akce → Platba s body**, viz Vytvoření objednávky.

# Otevírací doba a výjimky

Otevírací doba určuje, kdy je pobočka otevřená a kdy zákazníci mohou objednávat na webu a v aplikaci. Skládá se z týdenního rozvrhu a z výjimek pro konkrétní dny.

## Otevírací doba

Seznam má jeden řádek pro každý den v týdnu.

| Sloupec | Význam |
|---------|--------|
| **Den v týdnu** | Pondělí až neděle |
| **Zavřeno** | Zaškrtněte, pokud je pobočka ten den zavřená |
| **Čas otevření / Čas zavření** | Kdy je pobočka otevřená |
| **Čas začátku / konce příjmu objednávek** | Kdy lze objednávat |

### Úprava

Klikněte do řádku. Hodnoty se upravují přímo v seznamu.

Změny potvrďte tlačítkem **„Uložit"** nahoře, tlačítkem **„Zrušit"** je zahodíte.

### Pravidla

- Čas zavření musí být pozdější než čas otevření.
- Příjem objednávek musí začínat nejdříve při otevření a končit nejpozději při zavření.
- Začátek příjmu objednávek musí být před jeho koncem.
- Zaškrtnutím **Zavřeno** se časy vynulují.

Konec příjmu objednávek nastavte o něco dřív než zavírací dobu, aby kuchyň stihla poslední objednávky připravit.

## Výjimky otvírací doby {#vyjimky}

Výjimka mění provoz pobočky pro jeden konkrétní den, například o svátku, při inventuře nebo při krátké technické přestávce.

V seznamu je u každé výjimky pobočka, datum, důvod, zda se opakuje každý rok, **typ výjimky** a u pauzy časy **Pauza od** a **Pauza do**.

### Typy výjimek

| Typ | Co se v daný den stane | Kdy ho použít |
|-----|------------------------|---------------|
| **Zavřeno celý den** | Pobočka je zavřená a nepřijímá objednávky | Svátek, dovolená, inventura |
| **Alternativní otvírací doba** | Místo běžného rozvrhu platí jiné hodiny | Zkrácený nebo prodloužený provoz |
| **Pauza (nepřijímáme objednávky)** | Pobočka zůstává otevřená, jen v zadaném čase nepřijímá objednávky | Přestávka během dne, porada, výpadek |

### Společná pole

Klikněte na **„Nové"**. Tato pole se vyplňují u všech typů:

| Pole | Popis |
|------|-------|
| **Prodejní místo** | Pobočka, které se výjimka týká |
| **Datum uzavření** | Den, pro který výjimka platí |
| **Důvod** | Text, který uvidí zákazníci, například „Štědrý den" |
| **Opakující se každoročně** | Výjimka se použije každý rok ve stejný den |
| **Typ výjimky** | Jeden ze tří typů |

Pro jeden den může mít pobočka jen jednu výjimku. Při pokusu o druhou se zobrazí hláška „K tomuto datu již pro tuto pobočku existuje výjimka z uzavření."

### Zavřeno celý den

Stačí vyplnit společná pole. Zákazníci v daný den uvidí pobočku jako zavřenou s uvedeným důvodem.

### Alternativní otvírací doba

Po výběru typu se zobrazí část **Alternativní otevírací doba**. Všechny čtyři časy jsou povinné:

| Pole | Popis |
|------|-------|
| **Alternativní otevírací doba** | Kdy pobočka v daný den otevírá |
| **Alternativní zavírací doba** | Kdy zavírá |
| **Čas začátku příjmu objednávek** | Od kdy lze objednávat |
| **Čas konce příjmu objednávek** | Do kdy lze objednávat |

Alternativní hodiny běžný rozvrh pro daný den **nahrazují**. Pobočka tak může mít otevřeno i v čase, kdy má podle týdenního rozvrhu zavřeno.

Zavírací doba musí být pozdější než otevírací. Chybové hlášky u tohoto typu jsou zatím anglicky.

### Pauza

Po výběru typu se zobrazí část **Pauza**:

| Pole | Popis |
|------|-------|
| **Pauza od** | Od kdy pobočka nepřijímá objednávky |
| **Pauza do** | Kdy příjem objednávek znovu začne |

Během pauzy zůstává pobočka otevřená, jen nepřijímá nové objednávky. Zákazníkům se jako vysvětlení zobrazí text z pole **Důvod**. Napište do něj proto i to, kdy bude možné znovu objednat.

Konec pauzy musí být později než její začátek a oba časy musí být v rozmezí 0 až 24 hodin.

### Uložení, úprava a smazání

- Výjimku uložíte ikonou obláčku vedle názvu záznamu. Uloží se také sama, když formulář opustíte.
- Ikonou křížku rozpracovanou výjimku zahodíte.
- Existující výjimku upravíte kliknutím na řádek v seznamu.
- Smazat ji lze přes ozubené kolo vedle názvu záznamu.

Výjimka platí pro zákazníky okamžitě po uložení a ostatní manažeři a majitel o ní dostanou notifikaci. Rozpracovaný formulář, který nechcete uložit, proto zavřete křížkem, ne odchodem na jinou stránku.

## Rychlé vypnutí objednávek

Pokud potřebujete příjem objednávek zastavit hned, bez předem známého konce, nepoužívejte výjimku. Manažer má na pokladně v **Nastavení relace** přepínače **Přijímat objednávky** a **Rozvoz nedostupný**. Při vypnutí příjmu objednávek může napsat důvod, který uvidí zákazníci. Postup je na stránce Horní lišta a nastavení.

| Situace | Co použít |
|---------|-----------|
| Vím předem den a čas, kdy nebudeme přijímat objednávky | Výjimka typu **Pauza** |
| Potřebuji objednávky zastavit hned a nevím na jak dlouho | Přepínač **Přijímat objednávky** na pokladně |
| Celý den zavřeno | Výjimka **Zavřeno celý den** |
| Jiné hodiny než obvykle | Výjimka **Alternativní otvírací doba** |

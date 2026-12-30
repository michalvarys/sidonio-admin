# Šablony (Templates)

Šablona je připravený text SMS spolu s výchozím telefonem, limity a segmenty, pro které je určená. Při vytváření kampaně nebo plánu ji jen vyberete a všechno se vyplní. Najdete je v **SMS Gateway → Templates**.

Pořadí v seznamu měníte přetažením za úchyt vlevo. Stejné pořadí se pak nabízí při výběru šablony.

## Nastavení šablony

| Pole | Význam |
|------|--------|
| **Name** | Název šablony, například „Testovací kampaň“. Pojmenujte ji podle kódu a záměru |
| **Gateway Phone** | Telefon, ze kterého se šablona standardně posílá |
| **Active** | Vypnutá šablona se nenabízí, ale zůstává v historii |
| **Default Recipient Limit** | Kolika zákazníkům se kampaň pošle, pokud limit v kampani nezměníte (výchozí 100) |
| **Max Recipient Limit** | Nejvyšší povolený počet příjemců, pojistka proti omylu |
| **Exclude Contacted (days)** | Vynechá zákazníky, kterým v posledních N dnech přišla jakákoli SMS |
| **SMS Text** | Text zprávy |
| **Available Segments** | Segmenty, se kterými se šablona používá. Má-li šablona jediný segment, kampaň ho vybere sama |

## Jak psát text

- Pište **bez diakritiky**. Bez háčků a čárek se do jedné SMS vejde 160 znaků, s diakritikou jen 70. Text s diakritikou tak stojí dvojnásobek až trojnásobek SMS.
- Počítejte s tím, že se na konec přidá „odhl. sms: STOP“.
- Oslovení jménem: vložte `{{object.name}}`.
- Uveďte **slevový kód** a **odkaz** do aplikace, ideálně na konkrétní pobočku. Odkazy se v kampani automaticky zkrátí a měří se kliknutí.

Pro každou akci (kód, sleva, sezóna) mějte vlastní šablonu. Když akce skončí, šablonu vypněte, aby ji nikdo omylem nepoužil, a zkontrolujte plánovač, který ji může dál posílat.

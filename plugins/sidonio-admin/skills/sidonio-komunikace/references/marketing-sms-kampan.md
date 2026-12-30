# Nová kampaň (New Campaign)

Jednorázovou kampaň vytvoříte v **SMS Marketing → SMS Gateway → New Campaign**. Otevře se okno **Nová SMS kampaň**, ve kterém je vše na jedné obrazovce.

Ve videu je kampaň jen připravená a okno zavřené tlačítkem **Zrušit**, nic se neodeslalo. Na konci videa je detail už odeslané kampaně.

## Postup

1. **UTM Campaign** — vyberte kampaň, pod kterou se mají kliknutí a objednávky počítat (například „Happy Hours“).
2. **Template** — vyberte šablonu. Doplní se text, limity, telefon a u šablony s jedním segmentem i segment.
3. **Segment** — zkontrolujte nebo vyberte, koho kampaň osloví.
4. **Exclude Contacted (days)** — kolik dní musí uplynout od poslední SMS zákazníkovi.
5. **Recipient Limit** — kolik zákazníků maximálně (0 = všichni ze segmentu). Při limitu se vyberou náhodně.
6. Zkontrolujte **Náhled** vpravo:
   - **Matching Recipients** — kolik zákazníků splňuje segment,
   - **Will Send To** — kolika se SMS opravdu pošle,
   - **≈ SMS Segments** — kolik SMS to bude (dlouhý text nebo diakritika = více SMS na zprávu),
   - **Selected Capacity** a **Can Fit All** — zda vybrané telefony mají dost kapacity.
7. **Text SMS** — upravte text, pokud je potřeba.
8. **Add STOP message** — nechte zapnuté.
9. **Send Immediately** — zapnuté = odesílání začne hned; vypnuté = kampaň se vytvoří pozastavená a spustíte ji později.
10. **Gateway telefony** — zaškrtněte telefony, které mají posílat, u dvou SIM zvolte **SIM**.
11. Klikněte na **Vytvořit kampaň**.

Se zapnutým **Send Immediately** začnou telefony zprávy odesílat okamžitě. Před potvrzením zkontrolujte počet příjemců, text a odkaz. Pro první vyzkoušení vypněte **Send Immediately** nebo nastavte **Recipient Limit** na pár zákazníků.

## Sledování kampaně

Po vytvoření se otevře detail kampaně (SMS mailing). Najdete ho i v **SMS Marketing → SMS Marketing**.

- Nahoře jsou souhrny: odeslané, nedoručené, kliknutí, objednávky.
- Stav: **Návrh → Ve frontě → Odesílá se → Odesláno**.
- Přepínač **Paused** (u kampaně ve frontě nebo při odesílání) odesílání pozastaví. Opětovným vypnutím pokračuje.
- **Poslat přes telefon** vynutí konkrétní telefon.


# Sidonio Admin

Český plugin pro ovládání Odoo POS v přihlášeném prohlížeči. Pilotní veřejná verze obsahuje pět skillů a vybrané uživatelské návody. Vyžaduje prostředí s ovládáním prohlížeče a uživatelský účet s odpovídající rolí. Neobsahuje připojení k instanci ani přístupové údaje.

| Skill | Příklad zadání |
|---|---|
| [Pokladna](plugins/sidonio-admin/skills/sidonio-kasa/SKILL.md) | Zkontroluj, zda lze zrušit platbu. Nic neměň. |
| [Pobočka](plugins/sidonio-admin/skills/sidonio-pobocka/SKILL.md) | Ověř zítřejší otevírací dobu a výjimky. |
| [Nabídka](plugins/sidonio-admin/skills/sidonio-nabidka/SKILL.md) | Prověř, zda pobočka používá sdílený ceník. |
| [Data](plugins/sidonio-admin/skills/sidonio-data/SKILL.md) | Porovnej tržby za poslední dva celé měsíce. |
| [Komunikace](plugins/sidonio-admin/skills/sidonio-komunikace/SKILL.md) | Navrhni text kampaně bez odeslání. |

## Instalace a aktualizace

Správce workspace může [importovat marketplace z GitHubu](https://learn.chatgpt.com/docs/enterprise/plugin-management) z kořene tohoto repozitáře, větev main. Po importu nastavte dostupnost pro pilotní skupinu. Ověřte v novém chatu dostupnost pluginu a čtení správné pobočky. Před nasazením otestujte změny na testovací instanci s fiktivními daty a vypnutými externími platbami a zprávami.

Pro lokální kontrolu spusťte v kořeni s Pythonem 3 a PyYAML příkaz `python3 nastroje/balicek.py`. Výsledný ZIP ve složce dist je snímek verze bez synchronizace.

Do veřejných hlášení problémů ani příspěvků nevkládejte údaje zákazníků, účtenky, adresy instancí, snímky obrazovky z provozu nebo tajné klíče.

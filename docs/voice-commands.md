# Voice commands

<!-- agent-hint
covers: intents, required words, blocked phrases, screen output, languages
source: __init__.py, pyproject.toml, locale/
generated: no
verify: python3 docs/check_examples.py
see: index.md
-->

This page tells you what the skill matches, what it does with a request and which languages it has.

## Intents

The skill ID is `ovos-skill-fuster-quotes.openvoiceos`.

| Intent | Sentence file | Dialog file | The skill says |
| :--- | :--- | :--- | :--- |
| `fuster_quotes` | `fuster_quotes.intent` | `fuster_quotes.dialog` | one quote at random |
| `who` | `who.intent` | `who_was_joan_fuster.dialog` | who he was |
| `fuster_lifespan` | `intents/fuster_lifespan.intent` | `lifespan.dialog` | the date of his birth and the date of his death |

All the files are in `locale/<language>/`.
Each sentence file holds the example sentences of one intent.

## Words that a request must contain

Each intent has a `.required` file that lists forms of the name.
A request must contain one of these words to match the intent.
In English the words for a quote request are `fuster`, `fusters`, `fusterian` and `fusterians`.

Each language except Kabyle also has a `fuster_quotes.blacklist` file for the quote intent.
A request that contains one of its phrases does not match the quote intent.
In English the phrases are `fuster live` and `fuster alive`, so "when did Fuster live" does not get a quote.

`ovos-workshop` 9.10.0a1 or a later release reads the `.required` files.
The skill sends both lists with its intent registration, and the intent pipeline plugin applies them.

## Speech and screen

For each request the skill does these steps:

1. It reads the sentence from the dialog file of the session language.
2. It shows `gui/all/fuster.png` with the sentence as a caption.
3. It speaks the sentence, and it waits for the end of the speech for a maximum of 15 seconds.
4. It releases the screen.

OpenVoiceOS needs a GUI adapter plugin to show the image on a screen.
Without a screen, you hear the sentence only.

## Languages

The skill registers its intents for the `lang` value and for each `secondary_langs` value of `mycroft.conf`.
The sentences in this table come from the sentence files of each language.

| Language | Code | Ask for a quote | Ask who he was |
| :--- | :--- | :--- | :--- |
| Portuguese (Portugal) | `pt-PT` | "diz-me algo fusteriano" | "quem foi Joan Fuster" |
| Portuguese (Brazil) | `pt-BR` | "me diz algo fusteriano" | "quem foi Joan Fuster" |
| Spanish (Colombia) | `es-CO` | "dame algo fusteriano" | "quién fue Joan Fuster" |
| French | `fr-FR` | "donne-moi une citation de Joan Fuster" | "qui était Joan Fuster" |
| Italian | `it-IT` | "dammi qualcosa di fusteriano" | "chi era Joan Fuster" |
| German | `de-DE` | "sag mir etwas Fusterianisches" | "wer war Joan Fuster" |
| Dutch | `nl-NL` | "zeg me iets fusteriaans" | "wie was Joan Fuster" |
| Danish | `da-DK` | "fortæl mig noget Fusteriansk" | "hvem var Joan Fuster" |
| Kabyle | `kab` | no quote list | "anwa i d Yuwan Fuster" |
| Hindi | `hi-IN` | not supported | not supported |
| Bengali | `bn-IN` | not supported | not supported |
| Marwari | `mwr` | not supported | not supported |
| Catalan | `ca-ES` | "digue’m una cita de Joan Fuster" | "qui és Joan Fuster" |
| English | `en-US` | "tell me a quote from Joan Fuster" | "who was Joan Fuster" |
| Spanish (Spain) | `es-ES` | "dame algo fusteriano" | "quién fue Joan Fuster" |
| Basque | `eu-ES` | "esan zerbait fusteriarra" | "nor zen Joan Fuster" |
| Persian | `fa-IR` | "به من یک نقل قول از فوستر بگویید" | "درباره فوستر بگویید" |
| Galician | `gl-ES` | "dime algo fusteriano" | "quen foi Joan Fuster" |
| Polish | `pl-PL` | "Daj mi cytat od Fustera" | "kim był Fuster" |
| Russian | `ru-RU` | "Дайте мне цитату Фустера" | "Кто такой Фустер" |
| Swedish | `sv-SE` | "ge mig något Fusterianskt" | "vem var Joan Fuster" |

Kabyle has the sentences for a quote request but no `fuster_quotes.dialog` file.
The skill then says the text `fuster_quotes` in place of a quote ([issue #95](https://github.com/OpenVoiceOS/ovos-skill-fuster-quotes/issues/95)).
Kabyle has the dialog files of the other two intents.

---

[Home](index.md)

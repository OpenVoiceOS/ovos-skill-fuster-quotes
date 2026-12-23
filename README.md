# Joan Fuster Quotes skill

<!-- agent-hint
covers: what the skill does, how to install it, what to say and what it answers
source: __init__.py, pyproject.toml, locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill says quotes of Joan Fuster and answers questions about his life.
Joan Fuster was a Valencian essayist, poet and philosopher.
On a device with a screen and a GUI adapter plugin, the skill also shows his portrait with the sentence as a caption.

![Portrait of Joan Fuster](gui/all/fuster.png)

## Install

```bash
uv pip install --prerelease=allow ovos-skill-fuster-quotes
```

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.
The `--prerelease=allow` flag is necessary because the skill release that answers these requests and the `ovos-workshop` release that it needs are prereleases.
The skill needs no API key and makes no network request.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "tell me a quote from Joan Fuster" | a quote | A good book is always a provocation. |
| "what would Joan Fuster say" | a quote | A good book is always a provocation. |
| "who was Joan Fuster" | who he was | Joan Fuster was a Valencian essayist, poet, and philosopher, known for his influential works on Catalan culture and identity. |
| "when was Joan Fuster born" | his dates | Joan Fuster was born on November 23, 1922, and passed away on June 21, 1992 |
| "when did Fuster die" | his dates | Joan Fuster was born on November 23, 1922, and passed away on June 21, 1992 |
| "is Joan Fuster still alive" | his dates | Joan Fuster was born on November 23, 1922, and passed away on June 21, 1992 |

The skill picks each quote at random from a list, and the table shows one line of that list.

In other languages you can say "qui és Joan Fuster" (Catalan), "quem foi Joan Fuster" (Portuguese) or "qui était Joan Fuster" (French).
[Voice commands](docs/voice-commands.md) gives all the languages.

## Settings

The skill has no settings.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | The intents, the words that a request must contain, the screen output and the languages |
| [OVOS technical manual: ecosystem index](https://openvoiceos.github.io/beta-technical-manual/ecosystem-index/) | The list of OpenVoiceOS repositories, with this skill |

## Related projects

[ovos-workshop](https://github.com/OpenVoiceOS/ovos-workshop) is the framework that this skill uses.

## Credits

[TigreGotico](https://tigregotico.pt) developed this skill for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" width="128" alt="ILENIA logo"/>

> Aquest complement va ser finançat pel Ministeri per a la Transformació Digital i de la Funció Pública i pel Pla de Recuperació, Transformació i Resiliència - Finançat per la UE – NextGenerationEU dins del marc del projecte [ILENIA](https://proyectoilenia.es) amb referència 2022/TL22/00215337

## License

Apache 2.0, as `pyproject.toml` declares.

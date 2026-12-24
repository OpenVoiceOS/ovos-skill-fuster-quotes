# ovos-skill-fuster-quotes

An OpenVoiceOS skill that says quotes of Joan Fuster and answers who he was, when he was born and when he died.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | `JoanFusterQuotesSkill`, one handler for each of the three intents |
| `locale/<lang>/` | `.intent`, `.required`, `.blacklist`, `.dialog` and `skill.json` files |
| `gui/all/fuster.png` | The portrait that the skill shows |
| `pyproject.toml` | Package metadata, dependencies and the `ovos.plugin.skill` entry point |
| `version.py` | The version, which the release workflows write |
| `test/unittests/` | Plugin discovery, skill loading, locale parity and required words |
| `test/end2end/` | Intent routing with ovoscope, a golden utterance file for each language and a negative utterance file for most languages |
| `docs/` | User documentation, checked by `docs/check_examples.py` |

## Commands

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow '.[test]'
.venv/bin/python -m pytest test/unittests     # .github/workflows/build-tests.yml, coverage.yml
.venv/bin/python -m pytest test/end2end       # .github/workflows/ovoscope.yml
ruff check .                                  # .github/workflows/lint.yml
python3 docs/check_examples.py                # the tables of README.md and docs/
```

The install is not editable. Install again after you change the code or a locale file.
The `test/end2end` tests download intent models when the cache is empty.

## Rules that the tests and workflows enforce

- Each locale with intents has every `.intent` file that `en-US` has (`test_locale_intent_parity.py`).
- Each `.intent` file has a non-empty `.required` file beside it (`test_required_keywords.py`).
- Each golden utterance contains a word of that `.required` file (`test_required_keywords.py`).
- Each locale with intents has a `golden_utterances_<lang>.jsonl` file (`test_golden_utterances.py`).
- A golden row that does not reach its intent skips its test (`test_golden_utterances.py`).
- A row of a `negative_utterances_<lang>.jsonl` file that reaches an intent of the skill also skips its test.
- The `test/end2end` run fails when less than 80 % of its routing checks go right (`ovoscope_min_routing_rate` in `pyproject.toml`).
- The routing checks are the golden rows, the routes of `test_intents_en_us.py` and each negative row that an intent of the skill claims.
- `test_m2v_gate.py` does not use this rate: each of its rows must reach its intent.
- The three `en-US` dialog files share no line, and an intent speaks only lines of its own file (`test_intents_en_us.py`).
- The entry point `ovos-skill-fuster-quotes.openvoiceos` is discoverable (`test_plugin.py`).
- The `en-US` locale exists (`skill-check.yml`).

"""Compare the tables and lists of the pages with the source files. Exit 1 on a difference."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK",
           "kab", "hi-IN", "bn-IN", "mwr"]
GROUP = re.compile(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]")

errors = []
compared = 0


def check(what, got, expected):
    global compared
    compared += 1
    if got != expected:
        errors.append(f"{what}: page has {got!r}, source has {expected!r}")


def lines(path):
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


def resource(lang, name):
    found = sorted((LOCALE / lang).rglob(name))
    return lines(found[0]) if found else []


def normalize(sentence):
    return " ".join(sentence.lower().split()).rstrip("?.")


def expand(template):
    group = GROUP.search(template)
    if not group:
        return {normalize(template)}
    options = group[1].split("|") if group[1] is not None else group[2].split("|") + [""]
    return {sentence for option in options
            for sentence in expand(template[:group.start()] + option + template[group.end():])}


def contains(sentence, phrase):
    return re.search(rf"(?<!\w){re.escape(phrase.lower())}(?!\w)", normalize(sentence)) is not None


def matches(lang, intent, sentence):
    """True when the sentence is a line of the intent and passes its two word lists."""
    templates = resource(lang, f"{intent}.intent")
    return (any(normalize(sentence) in expand(t) for t in templates)
            and any(contains(sentence, w) for w in resource(lang, f"{intent}.required"))
            and not any(contains(sentence, w) for w in resource(lang, f"{intent}.blacklist")))


def table(page, header):
    """Rows of the table of `page` whose header row starts with `header`."""
    rows, inside = [], False
    for line in (ROOT / page).read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith(f"| {header} |"):
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not set(line) <= set("|:- "):
            rows.append(cells)
    if not rows:
        errors.append(f"{page}: no table with the header {header!r}")
    return rows


# handler of each intent file -> dialog that it renders
dialogs = {}
tree = ast.parse((ROOT / "__init__.py").read_text(encoding="utf-8"))
for method in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
    for decorator in method.decorator_list:
        if isinstance(decorator, ast.Call) and decorator.func.id == "intent_handler":
            render = next(n for n in ast.walk(method) if isinstance(n, ast.Call)
                          and getattr(n.func, "attr", "") == "render")
            dialogs[decorator.args[0].value.removesuffix(".intent")] = render.args[0].value

rows = table("docs/voice-commands.md", "Intent")
check("intents and dialogs",
      {r[0].strip("`"): (Path(r[1].strip("`")).stem, r[2].strip("`")) for r in rows},
      {i: (i, f"{d}.dialog") for i, d in dialogs.items()})
for row in rows:
    check(f"path of {row[1]}", (LOCALE / "en-US" / row[1].strip("`")).is_file(), True)

project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
page = (ROOT / "docs/voice-commands.md").read_text(encoding="utf-8")
check("install line", f"uv pip install --prerelease=allow {project['name']}\n" in readme, True)
check("skill id", re.search(r"The skill ID is `([^`]+)`", page)[1],
      next(iter(project["entry-points"]["ovos.plugin.skill"])))
check("skill reads no setting", "settings" in (ROOT / "__init__.py").read_text(), False)

for said, _result, answer in table("README.md", "You say"):
    said = said.strip('"')
    intent = next((i for i in dialogs if matches("en-US", i, said)), None)
    check(f"'{said}' matches an en-US intent", intent is not None, True)
    if intent:
        check(f"answer to '{said}'", answer in resource("en-US", f"{dialogs[intent]}.dialog"), True)

others = re.findall(r'"([^"]+)" \((Catalan|Portuguese|French)\)', readme)
check("README other languages", len(others), 3)
for said, name in others:
    lang = {"Catalan": "ca-ES", "Portuguese": "pt-PT", "French": "fr-FR"}[name]
    check(f"{lang} '{said}'", matches(lang, "who", said), True)

words = re.search(r"words for a quote request are (.+)\.", page)[1]
check("en-US required words", re.findall(r"`([^`]+)`", words),
      resource("en-US", "fuster_quotes.required"))
phrases = re.search(r"In English the phrases are (.+?), so", page)[1]
check("en-US blocked phrases", re.findall(r"`([^`]+)`", phrases),
      resource("en-US", "fuster_quotes.blacklist"))

shipped = {d.name for d in LOCALE.iterdir() if d.is_dir()}
rows = table("docs/voice-commands.md", "Language")
codes = [r[1].strip("`") for r in rows]
check("language order", codes, LEADERS + sorted(shipped - set(LEADERS)))
for code, (_name, _code, quote, who) in zip(codes, rows):
    if code not in shipped:
        check(f"{code} row", (quote, who), ("not supported", "not supported"))
        continue
    for intent, dialog in dialogs.items():
        check(f"{code} has {intent}.intent", bool(resource(code, f"{intent}.intent")), True)
        if dialog != "fuster_quotes":
            check(f"{code} has {dialog}.dialog", bool(resource(code, f"{dialog}.dialog")), True)
    if resource(code, "fuster_quotes.dialog"):
        check(f"{code} {quote}", matches(code, "fuster_quotes", quote.strip('"')), True)
    else:
        check(f"{code} quote cell", quote, "no quote list")
    check(f"{code} {who}", matches(code, "who", who.strip('"')), True)

check("languages without a blocked list", sorted(c for c in shipped
                                              if not resource(c, "fuster_quotes.blacklist")), ["kab"])
check("Kabyle sentence", "Each language except Kabyle also has" in page, True)

print(json.dumps({"compared": compared, "differences": len(errors)}))
for error in errors:
    print(error)
sys.exit(1 if errors else 0)

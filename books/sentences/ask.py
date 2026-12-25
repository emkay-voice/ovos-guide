"""Everything in this book that a parser says, asked again.

  pip install --pre ovos-sentence
  python books/sentences/ask.py [--print]

It writes every table in the chapters between <!-- asked: name --> and <!-- /asked -->. So when somebody mends a parser, the book says so.
"""
import pathlib, re, sys, warnings
from datetime import datetime
warnings.filterwarnings("ignore")
BOOK = pathlib.Path(__file__).resolve().parent
from ovos_date_parser import extract_datetime, extract_duration, nice_date_time, nice_duration, nice_time
from ovos_number_parser import extract_number, pronounce_number
from ovos_sentence import build, itself, take_apart
NOW = datetime(2026, 12, 25, 10, 0)            # a Friday morning
LANGS = {"en-US": "English", "da-DK": "Danish", "nb-NO": "Norwegian", "sv-SE": "Swedish", "de-DE": "German", "nl-NL": "Dutch",
         "fr-FR": "French", "fr-BE": "French in Belgium", "es-ES": "Spanish", "it-IT": "Italian", "pt-PT": "Portuguese", "eu-ES": "Basque", "fi-FI": "Finnish", "pl-PL": "Polish"}


def number(text, lang):
    n = extract_number(text, lang=lang)
    return "nothing" if n is False or n is None else f"{n:g}" if n < 1e6 else str(n)


def when(text, lang):
    r = extract_datetime(text, lang=lang, anchorDate=NOW)
    return (f"{r[0]:%A} {r[0].day} {r[0]:%B}, {r[0]:%H:%M}", r[1]) if r else ("nothing", text)


def long(text, lang):
    d = extract_duration(text, lang=lang)[0]
    if d is None:
        return "nothing"
    m, s = divmod(int(d.total_seconds()), 60)
    return f"{m} min" + (f" {s} s" if s else "")


def table(head, rows):
    return f"| {' | '.join(head)} |\n|{'---|' * len(head)}\n" + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in rows)


NUMBERS = [("forty three", "en-US"), ("treogfyrre", "da-DK"), ("dreiundvierzig", "de-DE"), ("fyrtiotre", "sv-SE"), ("quarante-trois", "fr-FR"), ("berrogeita hiru", "eu-ES")]
TABLES = {
    "forty-three": lambda: table(["", "They say", "Word for word", "OVOS reads"], [
        [LANGS[l], f"*{t}*", w, number(t, l)] for (t, l), w in zip(NUMBERS, ("forty, three", "three-and-forty", "three-and-forty", "forty-three, in one breath", "forty-three", "two-twenties-and three"))]),
    "ninety-seven": lambda: table(["", "97 is", "Word for word"], [
        [LANGS[l], f"*{pronounce_number(97, lang=l)}*", w] for l, w in (("en-US", "ninety, seven"), ("fr-FR", "four-twenties-seventeen"), ("fr-BE", "ninety-seven"), ("da-DK", "seven-and-half-fifth (times twenty)"), ("eu-ES", "four-twenties-and seventeen"))]),
    "apart": lambda: table(["Said", "Language", "OVOS reads"], [
        [f"*{t}*", LANGS[l], number(t, l)] for t, l in (("treogfyrre", "da-DK"), ("tre og fyrre", "da-DK"), ("dreiundvierzig", "de-DE"), ("drei und vierzig", "de-DE"), ("tre og førti", "nb-NO"), ("fyrtio tre", "sv-SE"), ("et hundrede og tre og fyrre", "da-DK"))]),
    "tuesday": lambda: table(["Said on a Friday morning", "OVOS reads"], [
        [f"*{t}*", when(t, "en-US")[0]] for t in ("tuesday", "tuesday at two", "tuesday at two in the afternoon", "next tuesday at two", "friday at two", "tonight at eight", "the day after tomorrow", "in half an hour")]),
    "two": lambda: table(["", "Said", "OVOS reads"], [
        [LANGS[l], f"*{t}*", when(t, l)[0]] for t, l in (("tuesday at two", "en-US"), ("tirsdag klokken to", "da-DK"), ("dienstag um zwei", "de-DE"), ("mardi à deux heures", "fr-FR"), ("el martes a las dos", "es-ES"), ("martedì alle due", "it-IT"))]),
    "half": lambda: table(["", "Said in the morning", "Word for word", "OVOS reads"], [
        [n, f"*{t}*", w, when(t, l)[0].split(", ")[1]] for n, t, w, l in (("English, in Britain", "half eight", "half (past) eight", "en-GB"), ("Danish", "halv otte", "half eight", "da-DK"), ("German", "halb acht", "half eight", "de-DE"), ("Dutch", "half acht", "half eight", "nl-NL"), ("Swedish", "halv åtta", "half eight", "sv-SE"), ("Spanish", "las siete y media", "the seven and half", "es-ES"), ("Portuguese", "sete e meia", "seven and half", "pt-PT"))]),
    "quarters": lambda: table(["Said", "OVOS reads"], [[f"*{t}*", when(t, "de-DE")[0].split(", ")[1]] for t in ("viertel acht", "halb acht", "dreiviertel acht", "acht uhr")]),
    "long": lambda: table(["Said", "Language", "OVOS reads"], [
        [f"*{t}*", LANGS[l], long(t, l)] for t, l in (("ten minutes", "en-US"), ("an hour and a half", "en-US"), ("a couple of minutes", "en-US"), ("halvanden time", "da-DK"), ("tre kvarter", "da-DK"), ("anderthalb stunden", "de-DE"), ("eine viertelstunde", "de-DE"), ("un quart d'heure", "fr-FR"))]),
    "silent": lambda: table(["Said", "It should be", "OVOS reads", "Left over"], [[f"*{t}*", s, when(t, "da-DK")[0].split(", ")[1], f"*{when(t, 'da-DK')[1]}*"] for t, s in (("fem minutter i halv otte", "19:25"),)]),
    "back": lambda: table(["", "Tuesday, 14:00", "19:30", "90 minutes"], [
        [LANGS[l], nice_date_time(datetime(2026, 12, 29, 14), lang=l, now=NOW), nice_time(datetime(2026, 12, 29, 19, 30), lang=l), nice_duration(5400, lang=l)] for l in ("en-US", "da-DK", "de-DE", "nl-NL", "fr-FR", "es-ES", "eu-ES", "fi-FI")]),
    "answers": lambda: table(["", "*Set an alarm for Tuesday at two*"], [[LANGS[l], build(take_apart("set an alarm for tuesday at two", "en-US", NOW), l)["text"]] for l in ("en-US", "da-DK", "nb-NO", "sv-SE", "de-DE", "nl-NL", "es-ES")]),
    "itself": lambda: table(["", "Understood", "What it said, and didn't know"], [[LANGS[l], f"{sum(r['ok'] for r in rows)} of {len(rows)}", ", ".join(f"*{r['says']}*" for r in rows if not r["ok"]) or "–"] for l in ("en-US", "da-DK", "nb-NO", "sv-SE", "de-DE", "nl-NL", "fr-FR", "es-ES", "fi-FI", "pl-PL") for rows in [itself(l, NOW)]]),
    "one-two": lambda: table(["", "1", "2", "30"], [[LANGS[l], *(nice_duration(60 * n, lang=l) for n in (1, 2, 30))] for l in ("en-US", "da-DK", "de-DE", "es-ES", "fi-FI", "pl-PL")]),
}


def main():
    made = {k: f() for k, f in TABLES.items()}
    if "--print" in sys.argv:
        for k, t in made.items():
            print(f"\n[{k}]\n{t}")
    used = set()
    for ch in sorted((BOOK / "chapters").glob("*.md")):
        old = ch.read_text()
        used |= set(re.findall(r"<!-- asked: ([\w-]+) -->", old))
        new = re.sub(r"<!-- asked: ([\w-]+) -->\n.*?<!-- /asked -->", lambda m: f"<!-- asked: {m[1]} -->\n{made[m[1]]}\n<!-- /asked -->", old, flags=re.S)
        if new != old:
            ch.write_text(new)
            print("updated", ch.name)
    if set(made) - used:
        print("not used:", ", ".join(sorted(set(made) - used)))


if __name__ == "__main__":
    main()

"""Build table-schema.json: the CSVW column description of data/words.csv and data/sentences.csv.

    python scripts/build_table_schema.py table-schema.json
"""
import json, sys
out = sys.argv[1]
FORMS = [
    # name, words.csv header, required, description, word example, sentence example
    ("neutral", "neutral", False, "geschlechtsneutrale Form", "Studierende",
     "Die Workshopleitung erklärte den Teilnehmenden die Ziele und den Ablauf des Seminars."),
    ("maskulinum", "maskulinum", True, "maskuline Form", "Studenten",
     "Der Workshopleiter erklärte den Teilnehmern die Ziele und den Ablauf des Seminars."),
    ("femininum", "femininum", True, "feminine Form", "Studentinnen",
     "Die Workshopleiterin erklärte den Teilnehmerinnen die Ziele und den Ablauf des Seminars."),
    ("inkl_Doppelpunkt", "inkl_Doppelpunkt ", False, "inklusive Form mit Doppelpunkt", "Student:innen",
     "Dier Workshopleiter:in erklärte den Teilnehmer:innen die Ziele und den Ablauf des Seminars."),
    ("inkl_Unterstrich", "inkl_Unterstrich", False, "inklusive Form mit Unterstrich", "Student_innen",
     "Dier Workshopleiter_in erklärte den Teilnehmer_innen die Ziele und den Ablauf des Seminars."),
    ("inkl_Sternchen", "inkl_Sternchen", False, "inklusive Form mit Sternchen", "Student*innen",
     "Dier Workshopleiter*in erklärte den Teilnehmer*innen die Ziele und den Ablauf des Seminars."),
    ("inkl_Schrägstrich", "inkl_Schrägstrich", False, "inklusive Form mit Schrägstrich", "Student/innen",
     "Dier Workshopleiter/in erklärte den Teilnehmer/innen die Ziele und den Ablauf des Seminars."),
    ("inkl_Grossbuchstaben", "inkl_Grossbuchstaben", False, "inklusive Form mit Großbuchstaben (Binnen-I)", "StudentInnen",
     "Dier WorkshopleiterIn erklärte den TeilnehmerInnen die Ziele und den Ablauf des Seminars."),
]
EMPTY = "; leer, wenn für den Eintrag keine solche Form angegeben ist"

def columns(table):
    cols = []
    for name, words_title, req, desc, w_ex, s_ex in FORMS:
        title = words_title if table == "words" else name
        ex = w_ex if table == "words" else s_ex
        cols.append({
            "name": name, "titles": title, "datatype": "string",
            # sentences.csv: only "neutral" has empty values
            "required": req if table == "words" else name != "neutral",
            "dc:description": f"{desc}, z. B. „{ex}“" + ("" if (req if table == "words" else name != "neutral") else EMPTY),
        })
    return cols

schema = {
    "@context": ["http://www.w3.org/ns/csvw", {"@language": "de"}],
    "dc:title": "Open Data für gendergerechte Sprache",
    "dc:description": "Spaltenvertrag der beiden CSV-Distributionen. Beide Tabellen haben dieselben acht Spalten, eine pro Form. Werte können ein führendes Leerzeichen haben (skipInitialSpace).",
    "dc:license": {"@id": "https://creativecommons.org/licenses/by-nc-sa/4.0/"},
    "dialect": {"header": True, "delimiter": ",", "encoding": "utf-8", "skipInitialSpace": True},
    "tables": [
        {"url": "data/words.csv",
         "dc:description": "Begriffe: ein Begriff pro Zeile, jede Spalte enthält ihn in einer Form.",
         "tableSchema": {"null": "", "columns": columns("words")}},
        {"url": "data/sentences.csv",
         "dc:description": "Beispielsätze: ein Satz pro Zeile, in jeder Spalte konsistent in einer Form formuliert. Die Zeilen sind nicht mit words.csv verknüpft.",
         "tableSchema": {"null": "", "columns": columns("sentences")}},
    ],
}
json.dump(schema, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(out, "a").write("\n")

"""Build dataset.ttl: the DCAT-AP description of this dataset for catalogue harvesting.

Links the CSV distributions at the commit that last changed data/, so the
links are stable. Rerun after changing the CSVs (and commit the data first):

    python scripts/build_dcat.py "$(git log -1 --format=%H -- data)" dataset.ttl

Requires rdflib.
"""
import sys
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCAT, DCTERMS, FOAF, OWL, RDF, SKOS, XSD
sha, out = sys.argv[1], sys.argv[2]
RAW = "https://raw.githubusercontent.com/CorrelAid/open-data-gender-sensitive-language"
DOC = f"{RAW}/main/dataset.ttl"
VCARD = Namespace("http://www.w3.org/2006/vcard/ns#")
LANG = Namespace("http://publications.europa.eu/resource/authority/language/")
DCATAP = Namespace("http://data.europa.eu/r5r/"); ADMS = Namespace("http://www.w3.org/ns/adms#")
STABLE = URIRef("http://publications.europa.eu/resource/authority/planned-availability/STABLE")
COMPLETED = URIRef("http://publications.europa.eu/resource/authority/distribution-status/COMPLETED")
CSV_FORMAT = URIRef("http://publications.europa.eu/resource/authority/file-type/CSV")
IRREG = URIRef("http://publications.europa.eu/resource/authority/frequency/IRREG")
PUBLIC = URIRef("http://publications.europa.eu/resource/authority/access-right/PUBLIC")
g = Graph(); g.bind("dcat", DCAT); g.bind("dct", DCTERMS); g.bind("foaf", FOAF); g.bind("vcard", VCARD); g.bind("dcatap", DCATAP); g.bind("adms", ADMS)
ds = URIRef(f"{DOC}#dataset")
cdl = URIRef("https://civic-data.de/#organization")
correlaid = URIRef("https://correlaid.org/#organization")
contact = URIRef("https://civic-data.de/id/contact")  # the CDL's shared contact point
lic = URIRef("https://creativecommons.org/licenses/by-nc-sa/4.0/")
csv = URIRef("http://www.iana.org/assignments/media-types/text/csv")
modified = Literal("2024-08-15", datatype=XSD.date)
L = lambda t, l: Literal(t, lang=l)

g.add((ds, RDF.type, DCAT.Dataset))
g.add((ds, DCTERMS.title, L("Datensatz für gendergerechte Sprache", "de")))
g.add((ds, DCTERMS.title, L("Dataset for gender-sensitive language", "en")))
g.add((ds, DCTERMS.description, L("Der Datensatz enthält Wörter und Beispielsätze in gendergerechter deutscher Sprache: 2.046 Begriffe (words.csv) und 2.007 Beispielsätze (sentences.csv), jeweils in neutraler, maskuliner, femininer und inklusiver Form (mit Doppelpunkt, Unterstrich, Sternchen, Schrägstrich und Großbuchstaben).", "de")))
g.add((ds, DCTERMS.description, L("Words and example sentences in gender-sensitive German: 2,046 terms (words.csv) and 2,007 example sentences (sentences.csv), each in neutral, masculine, feminine and inclusive form (with colon, underscore, asterisk, slash and capital letters).", "en")))
g.add((ds, DCTERMS.publisher, cdl))
g.add((ds, DCTERMS.creator, correlaid))
g.add((ds, DCTERMS.license, lic))
g.add((ds, DCTERMS.modified, modified))
g.add((ds, DCTERMS.language, LANG.DEU))
for k in ["gendergerechte Sprache", "genderinklusive Sprache", "genderneutrale Sprache", "NLP"]:
    g.add((ds, DCAT.keyword, L(k, "de")))
for k in ["gender-sensitive language", "gender-inclusive language", "gender-neutral language", "NLP"]:
    g.add((ds, DCAT.keyword, L(k, "en")))
g.add((ds, DCAT.landingPage, URIRef("https://github.com/CorrelAid/open-data-gender-sensitive-language")))
g.add((ds, DCAT.contactPoint, contact))
g.add((ds, DCATAP.availability, STABLE))
g.add((ds, DCTERMS.accrualPeriodicity, IRREG)); g.add((ds, DCTERMS.accessRights, PUBLIC))
THEME = "http://publications.europa.eu/resource/authority/data-theme/"
for code, de, en in [("SOCI", "Bevölkerung und Gesellschaft", "Population and society"),
                     ("EDUC", "Bildung, Kultur und Sport", "Education, culture and sport")]:
    th = URIRef(THEME + code)
    g.add((ds, DCAT.theme, th)); g.add((th, RDF.type, SKOS.Concept))
    g.add((th, SKOS.prefLabel, L(de, "de"))); g.add((th, SKOS.prefLabel, L(en, "en")))
schema = URIRef(f"{RAW}/main/table-schema.json")
g.add((schema, RDF.type, DCTERMS.Standard))
g.add((schema, DCTERMS.title, L("Spaltenvertrag (CSVW) für words.csv und sentences.csv", "de")))

for name, title_de, title_en in [("words", "Begriffe", "Terms"), ("sentences", "Beispielsätze", "Example sentences")]:
    d = URIRef(f"{DOC}#distribution-{name}"); url = URIRef(f"{RAW}/{sha}/data/{name}.csv")
    g.add((ds, DCAT.distribution, d))
    g.add((d, RDF.type, DCAT.Distribution))
    g.add((d, DCTERMS.title, L(f"{title_de} ({name}.csv)", "de"))); g.add((d, DCTERMS.title, L(f"{title_en} ({name}.csv)", "en")))
    g.add((d, DCAT.accessURL, url)); g.add((d, DCAT.downloadURL, url))
    g.add((d, DCAT.mediaType, csv)); g.add((d, DCTERMS.format, CSV_FORMAT)); g.add((d, DCTERMS.conformsTo, schema)); g.add((d, DCTERMS.license, lic)); g.add((d, DCTERMS.modified, modified))
    g.add((d, DCATAP.availability, STABLE)); g.add((d, ADMS.status, COMPLETED))

g.add((cdl, RDF.type, FOAF.Agent)); g.add((cdl, FOAF.name, Literal("Civic Data Lab"))); g.add((cdl, OWL.sameAs, URIRef("http://www.wikidata.org/entity/Q136186131")))
g.add((correlaid, RDF.type, FOAF.Agent)); g.add((correlaid, FOAF.name, Literal("CorrelAid e.V."))); g.add((correlaid, OWL.sameAs, URIRef("http://www.wikidata.org/entity/Q131764066")))
g.add((contact, RDF.type, VCARD.Kind)); g.add((contact, RDF.type, VCARD.Organization)); g.add((contact, VCARD.fn, L("Civic Data Lab", "de")))
g.add((contact, VCARD.hasEmail, URIRef("mailto:mail@civic-data.de"))); g.add((contact, VCARD.hasURL, URIRef("https://civic-data.de/kontakt/")))
g.add((lic, RDF.type, DCTERMS.LicenseDocument)); g.add((lic, DCTERMS.title, Literal("CC BY-NC-SA 4.0")))
g.add((csv, RDF.type, DCTERMS.MediaType)); g.add((CSV_FORMAT, RDF.type, DCTERMS.MediaTypeOrExtent))
g.add((IRREG, RDF.type, DCTERMS.Frequency)); g.add((PUBLIC, RDF.type, DCTERMS.RightsStatement)); g.add((LANG.DEU, RDF.type, DCTERMS.LinguisticSystem))
g.serialize(out, format="turtle")

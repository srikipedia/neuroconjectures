#!/usr/bin/env python3
"""Add references to data/references.json from PubMed, by PMID.

Metadata is fetched from NCBI E-utilities rather than typed by hand, so the
catalog cannot cite a paper that does not exist or drift onto a wrong title.

Usage:  python3 scripts/add_reference.py 31896716 27462810 ...

NCBI asks that automated clients identify themselves and stay under about three
requests per second without an API key. Set NCBI_API_KEY to raise the limit.
"""
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

REFS = pathlib.Path(__file__).resolve().parent.parent / "data" / "references.json"
EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
TOOL = "neuroconjectures"


def fetch(pmids):
    params = {"db": "pubmed", "id": ",".join(pmids), "retmode": "xml", "tool": TOOL}
    key = os.environ.get("NCBI_API_KEY")
    if key:
        params["api_key"] = key
    req = urllib.request.Request(EFETCH + "?" + urllib.parse.urlencode(params),
                                 headers={"User-Agent": TOOL})
    with urllib.request.urlopen(req, timeout=60) as r:
        return ET.fromstring(r.read())


def parse(article):
    pmid = article.findtext(".//PMID")
    doi = None
    for el in article.findall(".//ArticleId"):
        if el.get("IdType") == "doi":
            doi = el.text
    authors = article.findall(".//Author/LastName")
    year = article.findtext(".//PubDate/Year") or article.findtext(".//PubMedPubDate/Year")
    return {
        "pmid": pmid,
        "doi": doi,
        "title": (article.findtext(".//ArticleTitle") or "").rstrip("."),
        "journal": article.findtext(".//ISOAbbreviation"),
        "year": int(year) if year else None,
        "first_author": authors[0].text if authors else None,
        "n_authors": len(authors),
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
    }


def main(argv):
    pmids = [a for a in argv if a.isdigit()]
    if not pmids:
        print(__doc__)
        return 2

    doc = json.loads(REFS.read_text(encoding="utf-8"))
    refs = doc["references"]

    todo = [p for p in pmids if p not in refs]
    for p in pmids:
        if p not in todo:
            print(f"  already present: {p} — {refs[p]['title'][:60]}")
    if not todo:
        return 0

    root = fetch(todo)
    found = set()
    for art in root.findall(".//PubmedArticle"):
        rec = parse(art)
        if not rec["pmid"] or not rec["title"]:
            continue
        refs[rec["pmid"]] = rec
        found.add(rec["pmid"])
        print(f"  added: {rec['pmid']} — {rec['first_author']} ({rec['year']}) {rec['title'][:60]}")

    for p in set(todo) - found:
        print(f"  NOT FOUND in PubMed: {p}", file=sys.stderr)

    doc["references"] = dict(sorted(refs.items(),
                                    key=lambda kv: (kv[1]["year"] or 0, kv[1]["first_author"] or "")))
    REFS.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if found == set(todo) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

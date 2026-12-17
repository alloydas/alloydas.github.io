"""
fetch_publications.py
─────────────────────
Fetches all publications for Alloy Das from the OpenAlex API,
deduplicates arXiv preprints vs published versions,
and writes a BibTeX file to _bibliography/papers.bib.

Usage:
    python scripts/fetch_publications.py

Requires: requests, pyyaml  (pip install requests pyyaml)
"""

import re
import time
import requests
from pathlib import Path

# ── Config ────────────────────────────────────────────────────────────────────
OPENALEX_AUTHOR_ID = "A5007169005"
OUTPUT_PATH        = Path("_bibliography/papers.bib")
CITATIONS_PATH     = Path("_data/citations.yml")
PUB_STATS_PATH     = Path("_data/pub_stats.yml")
EMAIL              = "alloyuit@gmail.com"
BASE_URL           = "https://api.openalex.org"
HEADERS            = {"User-Agent": f"al-folio-fetcher/1.0 (mailto:{EMAIL})"}

# Papers to highlight on homepage (selected: true)
SELECTED_TITLES_KEYWORDS = [
    "FASTER",
    "FastTextSpotter",
    "Diving into the Depths",
    "Harnessing the Power",
    "Tricho-Vision",
]

# Sources considered as preprint servers (lower priority)
PREPRINT_SOURCES = {"arxiv", "ssrn", "biorxiv", "medrxiv", "researchsquare"}

# Manual link overrides keyed by cite-key (last_name + year + first_title_word).
# OpenAlex often lacks the arXiv id / open-access PDF, so supply them here.
#   "arxiv": arXiv id  -> renders an "arXiv" button (links to arxiv.org/abs/<id>)
#   "pdf":   filename in assets/pdf/  -> renders a "PDF" button (self-hosted)
# These survive re-runs of this script; do NOT hand-edit papers.bib for links.
MANUAL_LINKS = {
    "liu2026lightingaware":       {"arxiv": "2605.20436"},
    "das2026notesbank":           {"arxiv": "2504.09249"},
    "das2026seeing":              {"arxiv": "2610.22566"},
    "das2026cropcode":            {"arxiv": "2612.13988"},
    "das2025faster":              {"arxiv": "2308.02905"},
    "das2024fasttextspotter":     {"arxiv": "2408.14998"},
    "das2024diving":              {"arxiv": "2310.00558"},
    "das2024harnessing":          {"arxiv": "2310.00917"},
    "mazumder2025docgraphformer": {"pdf": "doc2graphformer.pdf"},
    "mazumder2025docgraphx":      {"pdf": "doc2graphx.pdf"},
    "pal2025icdar":               {"pdf": "icdar2025_hnu_challenge.pdf"},
}

# Display extras keyed by cite-key: venue badge (abbr), thumbnail in
# assets/img/publication_preview/ (preview), project page (website) and code.
# Badge colours live in _data/venues.yml. These survive re-runs of this script.
PUB_EXTRAS = {
    "das2026cropcode":            {"abbr": "arXiv", "preview": "cropcode.jpg",
                                   "website": "https://alloydas.github.io/CropCode/",
                                   "code": "https://anonymous.4open.science/r/CropCode"},
    "das2026seeing":              {"abbr": "arXiv", "preview": "seeing_seizures.jpg",
                                   "website": "https://alloydas.github.io/EEG-seizure-classification/",
                                   "poster": "Seeing_Seizures_WACV2027_poster.pdf"},
    "liu2026lightingaware":       {"abbr": "WACV", "preview": "lca.jpg",
                                   "website": "https://alloydas.github.io/LCA-SAM/",
                                   "code": "https://github.com/alloydas/LCA-SAM"},
    "das2026notesbank":           {"abbr": "ECML PKDD", "preview": "notesbank.jpg"},
    "bhattacharjee2026towards":   {"abbr": "WACV-W", "preview": "pathology_audit.jpg",
                                   "website": "https://histopathology-eval.github.io/"},
    "chowdhury2026deep":          {"abbr": "Springer"},
    "ghosh2025overview":          {"abbr": "FIRE"},
    "pal2025icdar":               {"abbr": "ICDAR", "preview": "hnu_challenge.jpg"},
    "mazumder2025docgraphformer": {"abbr": "ICDAR", "preview": "doc2graphformer.jpg",
                                   "code": "https://github.com/biswassanket/doc2graphformer"},
    "mazumder2025docgraphx":      {"abbr": "LNCS", "preview": "doc2graphx.jpg"},
    "das2025trichovision":        {"abbr": "Eco. Inf.", "preview": "tricho.jpg",
                                   "code": "https://github.com/alloydas/Tricho-Vision"},
    "das2025faster":              {"abbr": "WACV", "preview": "faster.jpg",
                                   "code": "https://github.com/alloydas/FASTER"},
    "das2024fasttextspotter":     {"abbr": "ICPR", "preview": "fasttextspotter.jpg",
                                   "code": "https://github.com/alloydas/Fast-Textspotter"},
    "das2024soft":                {"abbr": "KBS",
                                   "code": "https://github.com/alloydas/Softset-MSER-Based-Occluded-Scene-Text-Spotting"},
    "pradhan2024swinsight":       {"abbr": "MTA"},
    "das2024diving":              {"abbr": "ICRA", "preview": "da_textspotter.jpg",
                                   "code": "https://github.com/alloydas/DA-TextSpotter"},
    "das2024harnessing":          {"abbr": "WACV", "preview": "swin_testr.jpg",
                                   "code": "https://github.com/alloydas/TESTR_Eval"},
    "shivakumara2022new":         {"abbr": "IJPRAI"},
    "das2022automatic":           {"abbr": "AIP"},
    "chowdhury2021unet":          {"abbr": "Springer"},
}

# Title corrections keyed by DOI (lowercase, no https://doi.org/ prefix).
# OpenAlex sometimes scrapes junk into a title (e.g. a figure's alt text).
# The corrected title also drives the cite key and the Scholar-id match.
TITLE_OVERRIDES = {
    "10.1007/978-3-032-37676-3_40": "NoTeS-Bank: Benchmarking Vision-Language Models on Unstructured Academic and Scientific Note-Taking",
}

# Venue corrections keyed by DOI, for accepted papers OpenAlex still lists
# as preprints. "type" is the BibTeX entry type to emit.
VENUE_OVERRIDES = {
    "10.48550/arxiv.2609.29523": {  # short version accepted at the CVPath + Vision4Neuro workshop
        "venue": "Vision for Biomedical Discovery Workshop (CVPath + Vision4Neuro) at the IEEE/CVF Winter Conference on Applications of Computer Vision (WACV 2027), non-archival short paper",
        "type": "inproceedings",
    },
    "10.48550/arxiv.2605.20436": {  # Lighting-aware -> accepted at WACV 2027
        "venue": "IEEE/CVF Winter Conference on Applications of Computer Vision (WACV 2027)",
        "type": "inproceedings",
    },
}

# Preprints superseded by a published version whose title changed, so the
# title-based dedup cannot pair them. Keyed by DOI like TITLE_OVERRIDES.
SUPERSEDED_DOIS = {
    "10.48550/arxiv.2504.09249",  # NoTeS-Bank arXiv -> LNCS 2026
}
# ─────────────────────────────────────────────────────────────────────────────


def bare_doi(work: dict) -> str:
    doi = (work.get("doi") or "").lower()
    return doi[len("https://doi.org/"):] if doi.startswith("https://doi.org/") else doi


def apply_overrides(works: list) -> list:
    """Fix known-bad titles and drop superseded preprints."""
    kept = []
    for work in works:
        doi = bare_doi(work)
        if doi in SUPERSEDED_DOIS:
            print(f"  [override] Dropped superseded: '{work.get('title')}'")
            continue
        if doi in TITLE_OVERRIDES:
            work["title"] = TITLE_OVERRIDES[doi]
            print(f"  [override] Fixed title for {doi}")
        kept.append(work)
    return kept


def load_scholar_ids() -> dict:
    """
    Map normalized title -> Google Scholar publication id, read from
    _data/citations.yml (maintained by update-citations.yml).

    Keys in that file look like "<scholar_userid>:<publication_id>"; bib.liquid
    wants only the part after the colon, as `google_scholar_id`. Without that
    field the Google Scholar citation badge never renders.

    Missing file or missing PyYAML is not fatal — we just emit no ids.
    """
    if not CITATIONS_PATH.exists():
        print(f"  [scholar] {CITATIONS_PATH} not found — no citation badges")
        return {}
    try:
        import yaml
    except ImportError:
        print("  [scholar] PyYAML not installed — no citation badges")
        return {}

    try:
        data = yaml.safe_load(CITATIONS_PATH.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"  [scholar] could not parse {CITATIONS_PATH}: {exc}")
        return {}

    mapping = {}
    for key, meta in (data.get("papers") or {}).items():
        if ":" not in key or not isinstance(meta, dict):
            continue
        title = meta.get("title") or ""
        norm = normalize_title(title)
        if norm:
            mapping[norm] = key.split(":", 1)[1]
    print(f"  [scholar] loaded {len(mapping)} Scholar ids from {CITATIONS_PATH}")
    return mapping


def fetch_all_works(author_id: str) -> list:
    """Fetch all works for this author, handling pagination."""
    works = []
    base_params = (
        f"?filter=author.id:{author_id}"
        f"&sort=publication_year:desc"
        f"&per_page=100"
        f"&select=id,title,authorships,publication_year,primary_location,"
        f"doi,type,biblio,open_access,best_oa_location,ids,abstract_inverted_index"
    )
    url = f"{BASE_URL}/works{base_params}"
    page = 1
    while url:
        resp = requests.get(url, headers=HEADERS, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        batch = data.get("results", [])
        works.extend(batch)
        print(f"  Page {page}: fetched {len(batch)} works (total: {len(works)})")
        cursor = data.get("meta", {}).get("next_cursor")
        if cursor:
            url = f"{BASE_URL}/works{base_params}&cursor={cursor}"
            page += 1
            time.sleep(0.2)
        else:
            break
    return works


def normalize_title(title: str) -> str:
    """Normalize title for deduplication comparison."""
    if not title:
        return ""
    t = title.lower()
    # Replace punctuation with a space rather than deleting it: Scholar and
    # OpenAlex disagree about spacing around dashes ("x—y" vs "x — y"), and
    # deleting the dash would fuse the words on one side only.
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def is_preprint(work: dict) -> bool:
    """Return True if this work is a preprint (arXiv, SSRN, etc.)."""
    loc = work.get("primary_location") or {}
    source = loc.get("source") or {}
    source_name = (source.get("display_name") or "").lower()
    doi = (work.get("doi") or "").lower()

    for ps in PREPRINT_SOURCES:
        if ps in source_name:
            return True
    if "10.48550" in doi:  # arXiv DOI prefix
        return True
    if "10.2139" in doi:   # SSRN DOI prefix
        return True
    if work.get("type") == "preprint":
        return True
    return False


def deduplicate_works(works: list) -> list:
    """
    For each group of works with the same normalized title,
    keep only the best one — preferring published over preprint.
    """
    groups: dict[str, list] = {}
    for work in works:
        key = normalize_title(work.get("title", ""))
        if not key:
            continue
        groups.setdefault(key, []).append(work)

    deduped = []
    for key, group in groups.items():
        if len(group) == 1:
            deduped.append(group[0])
            continue

        published = [w for w in group if not is_preprint(w)]
        preprints  = [w for w in group if is_preprint(w)]

        if published:
            def venue_score(w):
                loc = w.get("primary_location") or {}
                source = loc.get("source") or {}
                name = source.get("display_name") or ""
                return 2 if name else 1

            best = max(published, key=lambda w: (venue_score(w), w.get("publication_year", 0)))
            deduped.append(best)
            removed = [w.get("title") for w in group if w is not best]
            print(f"  [dedup] Kept: '{best.get('title')}' | Removed duplicates: {len(removed)}")
        else:
            best = max(preprints, key=lambda w: w.get("publication_year", 0))
            deduped.append(best)

    print(f"\n✅ After deduplication: {len(deduped)} unique works (from {len(works)} total)")
    return deduped


def reconstruct_abstract(inverted_index) -> str:
    if not inverted_index:
        return ""
    positions = {}
    for word, pos_list in inverted_index.items():
        for p in pos_list:
            positions[p] = word
    if not positions:
        return ""
    return " ".join(positions[i] for i in sorted(positions))


def clean_latex(text: str) -> str:
    if not text:
        return ""
    replacements = [
        ("&", r"\&"), ("%", r"\%"), ("$", r"\$"),
        ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
        ("~", r"\textasciitilde{}"), ("^", r"\^{}"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def make_cite_key(work: dict, index: int) -> str:
    year = work.get("publication_year", "0000")
    title = work.get("title", "")
    words = re.sub(r"[^a-zA-Z\s]", "", title).split()
    title_part = words[0].lower() if words else f"work{index}"
    authorships = work.get("authorships", [])
    last_name = "das"
    if authorships:
        display = authorships[0].get("author", {}).get("display_name", "Das")
        parts = display.split()
        last_name = parts[-1].lower() if parts else "das"
    return f"{last_name}{year}{title_part}"


def format_authors(authorships: list) -> str:
    names = []
    for a in authorships:
        display = a.get("author", {}).get("display_name", "")
        if not display:
            continue
        parts = display.strip().split()
        if len(parts) >= 2:
            last = parts[-1]
            first = " ".join(parts[:-1])
            names.append(f"{last}, {first}")
        else:
            names.append(display)
    return " and ".join(names)


def get_venue(work: dict):
    loc = work.get("primary_location") or {}
    source = loc.get("source") or {}
    venue_name = source.get("display_name", "")
    work_type = work.get("type", "article")
    if work_type in ("proceedings-article", "paper-conference"):
        return venue_name, "inproceedings"
    if work_type == "preprint":
        return venue_name, "misc"
    return venue_name, "article"


def is_selected(title: str) -> bool:
    return any(kw.lower() in title.lower() for kw in SELECTED_TITLES_KEYWORDS)


def work_to_bibtex(work: dict, index: int, scholar_ids: dict = None) -> str:
    cite_key  = make_cite_key(work, index)
    title     = work.get("title", "Untitled")
    year      = work.get("publication_year", "")
    authors   = format_authors(work.get("authorships", []))
    venue, bib_type = get_venue(work)
    doi       = bare_doi(work)
    if doi in VENUE_OVERRIDES:
        venue    = VENUE_OVERRIDES[doi]["venue"]
        bib_type = VENUE_OVERRIDES[doi]["type"]

    arxiv_id = work.get("ids", {}).get("arxiv", "") or ""
    if arxiv_id.startswith("https://arxiv.org/abs/"):
        arxiv_id = arxiv_id[len("https://arxiv.org/abs/"):]

    oa = work.get("best_oa_location") or {}
    pdf_url = oa.get("pdf_url", "") or ""

    # Apply manual link overrides (arXiv id and/or self-hosted PDF filename).
    override = MANUAL_LINKS.get(cite_key, {})
    if override.get("arxiv"):
        arxiv_id = override["arxiv"]
    pdf_file = override.get("pdf", "")

    scholar_id = (scholar_ids or {}).get(normalize_title(title), "")

    abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
    abstract = clean_latex(abstract)
    selected = "true" if is_selected(title) else "false"

    biblio = work.get("biblio") or {}
    volume = biblio.get("volume", "") or ""
    issue  = biblio.get("issue", "") or ""
    pages  = ""
    if biblio.get("first_page") and biblio.get("last_page"):
        pages = f"{biblio['first_page']}--{biblio['last_page']}"

    extras = PUB_EXTRAS.get(cite_key, {})

    lines = [f"@{bib_type}{{{cite_key},"]
    lines.append(f"  title     = {{{{{clean_latex(title)}}}}},")
    lines.append(f"  author    = {{{authors}}},")
    lines.append(f"  year      = {{{year}}},")

    if bib_type == "article":
        lines.append(f"  journal   = {{{{{clean_latex(venue)}}}}},")
        if volume: lines.append(f"  volume    = {{{volume}}},")
        if issue:  lines.append(f"  number    = {{{issue}}},")
        if pages:  lines.append(f"  pages     = {{{pages}}},")
    elif bib_type == "inproceedings":
        lines.append(f"  booktitle = {{{{{clean_latex(venue)}}}}},")
        if pages:  lines.append(f"  pages     = {{{pages}}},")

    if doi:      lines.append(f"  doi       = {{{doi}}},")
    if arxiv_id: lines.append(f"  arxiv     = {{{arxiv_id}}},")
    if pdf_file: lines.append(f"  pdf       = {{{pdf_file}}},")
    if scholar_id:
        lines.append(f"  google_scholar_id = {{{scholar_id}}},")
    # An open-access PDF link is shown as "PDF" unless a self-hosted PDF exists.
    if pdf_url and not pdf_file:
        lines.append(f"  pdf       = {{{pdf_url}}},")
    for field in ("abbr", "preview", "website", "code", "poster"):
        if extras.get(field):
            lines.append(f"  {field:<9} = {{{extras[field]}}},")
    if abstract: lines.append(f"  abstract  = {{{abstract}}},")

    lines.append(f"  selected  = {{{selected}}},")
    lines.append(f"  bibtex_show = {{true}},")
    lines.append("}")
    return "\n".join(lines)


def write_pub_stats(works: list) -> None:
    """
    Write per-year publication counts to _data/pub_stats.yml.

    The "Publication Timeline" chart on the homepage reads this, so the bar
    chart stays in step with the bibliography instead of being hand-edited
    every time a paper lands.
    """
    counts = {}
    for w in works:
        year = w.get("publication_year")
        if year:
            counts[int(year)] = counts.get(int(year), 0) + 1

    lines = [
        "# ─────────────────────────────────────────────────────────────────",
        "# pub_stats.yml  —  auto-generated by scripts/fetch_publications.py",
        "# Drives the Publication Timeline chart in _pages/about.md",
        "# DO NOT EDIT MANUALLY — re-run the script or GitHub Action",
        "# ─────────────────────────────────────────────────────────────────",
        "years:",
    ]
    for year in sorted(counts):
        lines.append(f"  - year: {year}")
        lines.append(f"    count: {counts[year]}")
    lines.append(f"total: {sum(counts.values())}")

    first = sum(
        1 for w in works
        if ((((w.get("authorships") or [{}])[0].get("author") or {}).get("id")) or "").endswith(OPENALEX_AUTHOR_ID)
    )
    lines.append(f"first_author: {first}")

    PUB_STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
    PUB_STATS_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    span = f"{min(counts)}–{max(counts)}" if counts else "none"
    print(f"\n\U0001F4CA Wrote {PUB_STATS_PATH} ({sum(counts.values())} papers, {span})")


def main():
    print("🔍 Fetching publications from OpenAlex...")
    print(f"   Author ID: {OPENALEX_AUTHOR_ID}\n")

    print("📚 Fetching works...")
    works = fetch_all_works(OPENALEX_AUTHOR_ID)
    print(f"\n📄 Total works fetched: {len(works)}")

    print("\n🩹 Applying title overrides...")
    works = apply_overrides(works)

    print("\n🔧 Deduplicating preprints vs published versions...")
    works = deduplicate_works(works)

    works.sort(key=lambda w: w.get("publication_year", 0), reverse=True)

    if not works:
        print("⚠️  No works found.")
        return

    print("\n\U0001F393 Loading Google Scholar ids...")
    scholar_ids = load_scholar_ids()

    bib_entries = [work_to_bibtex(w, i, scholar_ids) for i, w in enumerate(works)]
    matched = sum(1 for e in bib_entries if "google_scholar_id" in e)
    print(f"   Scholar ids attached to {matched}/{len(bib_entries)} entries")

    header = (
        "% ─────────────────────────────────────────────────────────────────\n"
        "% papers.bib  —  auto-generated by fetch_publications.py\n"
        "% Source: OpenAlex API (https://api.openalex.org)\n"
        "% OpenAlex Author ID: A5007169005\n"
        "% DO NOT EDIT MANUALLY — re-run the script or GitHub Action to refresh\n"
        "% ─────────────────────────────────────────────────────────────────\n\n"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(header + "\n\n".join(bib_entries), encoding="utf-8")
    print(f"\n✅ Written {len(bib_entries)} unique entries to {OUTPUT_PATH}")

    write_pub_stats(works)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: Apache-2.0
"""Render the public, self-contained paragraph explorer from the source register."""
import argparse
from base64 import b64encode
from functools import partial
from html import escape
import re
from pathlib import Path

from check_coverage import GROUPS, PUBLISHER, group_locations, navigation

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "index.html"
REPO = "https://github.com/andydrewie/lean-ifrs-sustainability"
RAW = "https://raw.githubusercontent.com/andydrewie/lean-ifrs-sustainability/main"
RELEASE_TAG = "public-pilot-2"

# Additional search terms for individual addresses used in the public brief.
FOCUS = {
    ("S1", "17"): "materiality", ("S1", "18"): "materiality",
    ("S1", "B25"): "materiality", ("S1", "20"): "reporting entity",
    ("S1", "64"): "reporting period", ("S1", "70"): "comparative Scope 3",
    ("S2", "29"): "Scope 3 greenhouse gas emissions 29(a)(i)(3)",
    ("S2", "C1"): "first application effective date",
    ("S2", "C2"): "first application date",
    ("S2", "C3"): "Scope 3 transition comparative",
    ("S2", "C4"): "Scope 3 transition election C4(b)",
    ("S2", "C5"): "Scope 3 transition comparative",
}


# Common search terms supplement the original high-level navigation labels.
TOPIC_TERMS = {
    ("S1", "Presentation and the reader’s perspective"): "fair presentation",
    ("S1", "Assessing what matters to users"): "materiality aggregation",
    ("S1", "Core disclosures and oversight"): "governance",
    ("S2", "Oversight and management responsibilities"): "governance",
    ("S2", "Measuring greenhouse gases"): "GHG emissions",
    ("S2", "Scope 3 estimates and data quality"): "Scope 3 value chain measurement",
    ("S2", "Emissions associated with financing"): "financed emissions",
}


def issuer_link(standard, locator):
    return f"{PUBLISHER}/issb{standard.lower()}.html#IFRS-{standard}_{locator}"


def project_link(path, label, fragment="", style="", *, standalone=False, release_tag=RELEASE_TAG):
    ref = release_tag if standalone else "main"
    live = f"{REPO}/blob/{ref}/{path}{fragment}"
    if standalone:
        return f'<a class="{style}" href="{live}">{escape(label)}</a>'
    return f'<a class="{style}" href="../{path}{fragment}" data-hosted="{live}">{escape(label)}</a>'


def asset_path(filename):
    return f"../media/{filename}"


def embedded_media(filename, mime):
    encoded = b64encode((ROOT / "media" / filename).read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def source_groups():
    sections = []
    for standard, groups in GROUPS.items():
        for topic, prefix, first, last in groups:
            links = []
            for locator in group_locations(prefix, first, last):
                visible = "Appendix A glossary" if locator == "APPA" else locator
                terms = " ".join((TOPIC_TERMS.get((standard, topic), ""),
                                  FOCUS.get((standard, locator), ""))).strip()
                links.append(
                    f'<a class="address" href="{issuer_link(standard, locator)}" '
                    f'data-address="{locator}" data-extra="{escape(terms, quote=True)}" '
                    f'aria-label="IFRS {standard} {escape(visible)}">{escape(visible)}</a>'
                )
            sections.append(
                f'<section class="topic" data-standard="{standard}" '
                f'data-topic="{escape(topic, quote=True)}">'
                f'<header><span class="series {standard.lower()}">{standard}</span>'
                f'<h3>{escape(topic)}</h3></header>'
                f'<div class="addresses">{" ".join(links)}</div></section>'
            )
    return "\n".join(sections)


STYLE = """
:root {
  color-scheme: light;
  --ink: #1d2b2b; --muted: #4b5c58; --teal: #075b4e; --dark: #133d35;
  --rule: #cbd3cd; --paper: #faf9f4; --white: #fffefa; --soft: #e7f0e9;
  font-family: "Source Sans 3", "Segoe UI", Arial, sans-serif;
}
* { box-sizing: border-box; }
html { scroll-padding-top: 20px; }
body { margin: 0; color: var(--ink); background: var(--paper); }
a { color: var(--teal); text-underline-offset: .22em; }
button, input { font: inherit; }
button { cursor: pointer; }
:focus-visible { outline: 3px solid #ad5e07; outline-offset: 3px; }
[hidden] { display: none !important; }
.skip { position: absolute; left: 12px; top: -90px; padding: 12px; background: white; z-index: 5; }
.skip:focus { top: 10px; }
.wrap { width: min(calc(100% - 48px), 1200px); margin: auto; }
.site-head { border-bottom: 1px solid var(--rule); }
.site-head .wrap, .site-head nav, .site-name { display: flex; align-items: center; gap: 20px; }
.site-head .wrap { justify-content: space-between; min-height: 62px; }
.site-name { gap: 11px; color: var(--ink); font-size: .94rem; font-weight: 700; }
.logo { width: 22px; height: 22px; border: 2px solid var(--teal); border-radius: 3px; position: relative; }
.logo::after { content: ""; position: absolute; inset: 4px 5px 4px 2px; border-right: 2px solid var(--teal); transform: skew(-17deg); }
.site-head nav a { font-size: .9rem; text-decoration: none; }
.site-head nav a:hover, .site-head nav a:focus { text-decoration: underline; }
.hero { padding: 43px 0 30px; }
h1, .case-title, .film-title { font-family: "Source Serif 4", Georgia, serif; font-weight: 500; }
h1 { margin: 0 0 11px; font-size: clamp(2.5rem, 6vw, 4.5rem); letter-spacing: -.055em; line-height: 1.04; }
.hero p { margin: 0; color: var(--muted); line-height: 1.6; max-width: 68ch; }
.layout { display: grid; grid-template-columns: minmax(0, 1fr) minmax(275px, 345px); gap: 40px; align-items: start; }
.search-panel { border-top: 3px solid var(--dark); border-bottom: 1px solid var(--rule); padding: 17px 0 14px; }
.search-panel label[for="query"] { display: block; font-weight: 700; font-size: .85rem; margin-bottom: 8px; }
.search-wrap { display: flex; align-items: center; border: 1px solid #8c9e93; background: var(--white); border-radius: 5px; padding: 0 12px; }
.search-wrap:focus-within { outline: 2px solid var(--teal); }
.search-icon { width: 16px; height: 16px; border: 1.8px solid #5c7267; border-radius: 50%; position: relative; margin-right: 6px; }
.search-icon::after { content: ""; width: 7px; height: 2px; background: #5c7267; position: absolute; right: -5px; bottom: -2px; transform: rotate(45deg); }
#query { min-width: 0; width: 100%; border: 0; background: transparent; color: var(--ink); padding: 13px 11px; font-size: 1rem; }
#query:focus { outline: 0; }
.shortcut { padding: 1px 6px; border: 1px solid var(--rule); border-radius: 3px; color: var(--muted); font-size: .85rem; }
.filters { display: flex; justify-content: space-between; gap: 16px; align-items: center; flex-wrap: wrap; margin-top: 12px; }
fieldset { border: 0; padding: 0; margin: 0; display: flex; gap: 3px; }
.sr { position: absolute; width: 1px; height: 1px; padding: 0; border: 0; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.tool-pill { position: relative; }
.tool-pill input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; z-index: 1; cursor: pointer; }
.tool-pill span { display: inline-block; padding: 6px 12px; border-radius: 4px; color: var(--muted); font-size: .85rem; cursor: pointer; }
.tool-pill input:checked + span { color: white; background: var(--dark); }
.tool-pill input:focus-visible + span { outline: 3px solid #ad5e07; outline-offset: 2px; }
#count { color: var(--muted); font-size: .85rem; }
.topic { display: grid; grid-template-columns: 220px 1fr; gap: 18px; border-bottom: 1px solid var(--rule); padding: 17px 0; }
.topic header { align-self: start; }
.series { font-family: "IBM Plex Mono", monospace; font-size: .72rem; font-weight: 700; letter-spacing: .03em; }
.s1 { color: #0b6852; } .s2 { color: #744a21; }
.topic h3 { margin: 4px 0 0; font-size: 1rem; line-height: 1.25; font-weight: 650; }
.addresses { display: flex; flex-wrap: wrap; gap: 5px; align-content: start; }
.address { background: var(--white); color: var(--ink); border: 1px solid var(--rule); border-radius: 3px; min-width: 32px; min-height: 30px; padding: 5px 6px; text-align: center; font: .85rem/1.25 "IBM Plex Mono", monospace; text-decoration: none; }
.address:hover, .address:focus { border-color: var(--teal); color: var(--teal); background: var(--soft); }
#empty { padding: 20px 0; }
#reset { border: 1px solid var(--teal); border-radius: 3px; background: transparent; padding: 6px 12px; color: var(--teal); }
.side { display: grid; gap: 20px; }
.card { border: 1px solid var(--rule); background: var(--white); padding: 21px; border-radius: 5px; }
.case { background: #eef3ee; border-top: 3px solid var(--dark); }
.eyebrow { font: .76rem "IBM Plex Mono", monospace; color: var(--teal); margin: 0 0 9px; }
.case-title, .film-title { margin: 0 0 11px; font-size: 1.85rem; line-height: 1.1; letter-spacing: -.035em; }
.card p:not(.eyebrow) { line-height: 1.5; font-size: .94rem; margin: 9px 0 14px; }
.case-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; }
.primary { display: inline-block; color: #fff; background: var(--dark); padding: 9px 12px; border-radius: 3px; font-weight: 650; font-size: .88rem; text-decoration: none; }
.primary:hover { background: var(--teal); }
.source-list { list-style: none; padding: 0; margin: 19px 0 0; }
.source-list li { border-top: 1px solid var(--rule); padding: 7px 0; }
.source-list a { font-size: .88rem; }
.film { padding: 17px; }
.film-title { font-size: 1.5rem; }
video { display: block; background: #152723; width: 100%; aspect-ratio: 16 / 9; margin: 10px 0; border-radius: 2px; }
.utility, .footer { font-size: .85rem; }
.footer { margin-top: 32px; padding: 19px 0 27px; border-top: 1px solid var(--rule); color: var(--muted); display: flex; flex-wrap: wrap; gap: 16px; }
@media (max-width: 960px) { .layout { gap: 24px; grid-template-columns: minmax(0,1fr) 280px; } .topic { grid-template-columns: 145px 1fr; } }
@media (max-width: 730px) {
  .wrap { width: calc(100% - 30px); }
  .site-head .wrap { min-height: 52px; } .site-head nav { gap: 12px; } .site-head nav a { font-size: .83rem; }
  .site-name { font-size: .82rem; gap: 6px; } .logo { width: 18px; height: 18px; }
  .hero { padding: 30px 0 22px; }
  .layout { display: flex; flex-direction: column; }
  .left, .side { width: 100%; }
  .topic { grid-template-columns: minmax(90px, 40%) 1fr; gap: 10px; }
  .shortcut { display: none; }
}
@media (max-width: 400px) { .site-head .wrap { flex-wrap: wrap; gap: 4px 12px; padding-block: 8px; } }
"""

SCRIPT = r"""
const pageIsHosted = location.hostname.endsWith(".github.io");
if (pageIsHosted) {
  document.querySelectorAll("a[data-hosted]").forEach(link => { link.href = link.dataset.hosted; });
}
const player = document.querySelector("video");
const fallbackVideo = player.dataset.hosted;
if (pageIsHosted && player.dataset.hosted) {
  player.poster = player.dataset.hostedPoster;
  player.src = fallbackVideo;
} else if (player.dataset.local) {
  player.src = player.dataset.local;
  player.addEventListener("error", () => {
    if (location.protocol !== "file:" && player.src !== fallbackVideo) player.src = fallbackVideo;
  });
}
const saveFilm = document.getElementById("save-film");
if (saveFilm) saveFilm.href = player.querySelector("source").src;
const query = document.getElementById("query");
const filters = document.getElementById("filters");
const count = document.getElementById("count");
const empty = document.getElementById("empty");
const topics = [...document.querySelectorAll(".topic")];
const normalize = value => value.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
const searchIndex = topics.map(topic => ({
  topic: topic,
  standard: topic.dataset.standard.toLowerCase(),
  links: [...topic.querySelectorAll(".address")].map(link => ({
    link: link,
    address: link.dataset.address.toLowerCase(),
    terms: normalize([topic.dataset.standard, topic.dataset.topic, link.textContent, link.dataset.extra].join(" "))
  }))
}));

function applySearch() {
  const chosen = filters.querySelector("input:checked").value;
  const raw = query.value.toLowerCase().trim();
  const standardPrefix = raw.match(/^(?:ifrs\s*)?(s[12])\b[\s.,:–-]*/);
  const wantedStandard = standardPrefix ? standardPrefix[1] : "";
  const term = standardPrefix ? raw.slice(standardPrefix[0].length) : raw;
  const addressQuery = term.match(/^(?:paragraph\s*|para\.?\s*|§\s*)?([a-e]?\d+)(?:\s*\([a-z0-9]+\))*$/);
  const words = normalize(term).split(/\s+/).filter(Boolean);
  let shown = 0;
  for (const group of searchIndex) {
    const enabled = (chosen === "all" || chosen === group.standard) &&
      (!wantedStandard || wantedStandard === group.standard);
    let visible = 0;
    for (const entry of group.links) {
      const matches = enabled && (addressQuery ? entry.address === addressQuery[1] :
        words.every(word => entry.terms.includes(word)));
      entry.link.hidden = !matches;
      if (matches) visible++;
    }
    group.topic.hidden = visible === 0;
    shown += visible;
  }
  count.textContent = shown.toLocaleString() + (shown === 1 ? " location" : " locations");
  empty.hidden = shown !== 0;
}
query.addEventListener("input", applySearch);
filters.addEventListener("change", applySearch);
document.getElementById("reset").addEventListener("click", () => {
  query.value = "";
  document.getElementById("all").checked = true;
  applySearch();
  query.focus();
});
document.addEventListener("keydown", event => {
  if (event.key === "/" && !event.altKey && !event.ctrlKey && !event.metaKey &&
      !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) {
    event.preventDefault();
    query.focus();
  }
});
query.addEventListener("keydown", event => {
  if (event.key === "Enter") {
    const first = document.querySelector(".topic:not([hidden]) .address:not([hidden])");
    if (first) { event.preventDefault(); first.focus(); }
  }
});
applySearch();
"""


def render(*, standalone=False, release_tag=RELEASE_TAG):
    navigation()  # Verify the source register before linking its locations.
    link = partial(project_link, standalone=standalone, release_tag=release_tag)
    readme = link("README.md", "Project overview")
    brief = link("examples/scope3/evidence.md", "Read the case evidence", "#scope3-case", "primary")
    paired = link("examples/scope3/investigation.md", "Inspect the model and counterexamples", style="utility")
    template = link(".github/ISSUE_TEMPLATE/source-review.md", "Review template")
    coverage = link("COVERAGE.md", "Full source map")
    video_name = "scope3-narrated.mp4"
    poster_name = "scope3-review-poster.png"
    captions = embedded_media("scope3-narrated.vtt", "text/vtt;charset=utf-8")
    transcript = link("media/scope3-narrated-transcript.md", "Read the narrated transcript")
    silent = link("media/scope3-review.mp4", "Silent MP4 on GitHub" if standalone else "Silent MP4")
    if standalone:
        poster = embedded_media(poster_name, "image/png")
        video = embedded_media(video_name, "video/mp4")
        player_paths = ""
        watch = f'<a id="save-film" href="#film" download="{video_name}">Save MP4</a>'
    else:
        poster, video = asset_path(poster_name), asset_path(video_name)
        player_paths = (f'data-local="{video}" data-hosted="{RAW}/media/{video_name}" '
                        f'data-hosted-poster="{RAW}/media/{poster_name}"')
        watch = link(f"media/{video_name}", "Open MP4").replace(f"{REPO}/blob/main/", f"{RAW}/")
    repository_href = f"{REPO}/tree/{release_tag}" if standalone else REPO
    case_links = [
        ("S2", "29__IFRS-S2_29_a_i_3", "S2 29(a)(i)(3) · Scope 3 metric"),
        ("S1", "70", "S1 70 · Comparative information"),
        ("S2", "C3", "S2 C3 · Pre-adoption periods"),
        ("S2", "C4", "S2 C4(b) · Initial election"),
        ("S2", "C5", "S2 C5 · Later comparatives"),
    ]
    sources = "".join(f'<li><a href="{issuer_link(s, c)}">{escape(label)}</a></li>'
                      for s, c, label in case_links)
    total = sum(len(group_locations(prefix, first, last))
                for groups in GROUPS.values() for _, prefix, first, last in groups)
    return f"""<!doctype html>
<!-- SPDX-License-Identifier: Apache-2.0 -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>IFRS S1 &amp; S2 paragraph explorer</title><style>{STYLE}</style></head>
<body><a href="#query" class="skip">Skip to paragraph search</a>
<header class="site-head"><div class="wrap">
<div class="site-name"><span class="logo" aria-hidden="true"></span>Sustainability review index</div>
<nav aria-label="Main"><a href="#example">Worked example</a><a href="#film">Film</a></nav></div></header>
<main class="wrap"><header class="hero"><h1>IFRS paragraph explorer</h1>
<p>Browse IFRS S1 and S2 as issued in June 2023. Each location opens the official text at the IFRS Foundation.</p></header>
<div class="layout"><section class="left" aria-label="Paragraph directory">
<div class="search-panel"><label for="query">Find a paragraph or topic</label>
<div class="search-wrap"><span class="search-icon" aria-hidden="true"></span><input id="query" type="search" placeholder="Try S2 C4, materiality or Scope 3" autocomplete="off" aria-describedby="search-tip"><kbd class="shortcut" aria-hidden="true">/</kbd></div>
<p id="search-tip" class="sr">Press slash to focus search. Press Enter to focus the first match. Tab through links to open a source.</p>
<div class="filters"><fieldset id="filters"><legend class="sr">Filter by standard</legend>
<label class="tool-pill"><input type="radio" id="all" name="std" value="all" checked><span>All</span></label>
<label class="tool-pill"><input type="radio" name="std" value="s1"><span>IFRS S1</span></label>
<label class="tool-pill"><input type="radio" name="std" value="s2"><span>IFRS S2</span></label>
</fieldset><span id="count" role="status">{total} locations</span></div></div>
<p class="utility">300 numbered paragraphs and two Appendix A glossaries. {coverage}</p>
<div id="empty" hidden><p>No locations match this search.</p><button id="reset" type="button">Clear filters</button></div>
<div class="groups">{source_groups()}</div></section>
<aside class="side" aria-label="Worked example and film"><section class="card case" id="example">
<p class="eyebrow">Worked Example 01</p><h2 class="case-title">Scope 3 across two reporting years</h2>
<p>The manufacturer used first-year Scope 3 relief in 2025. Under the project’s reading, it can omit the 2025 comparative in 2026 if it continues that relief. Its material 2026 current amount is required. The model derives the two disclosure duties from the report facts and the election history.</p>
<div class="case-actions">{brief} {paired}</div>
<ul class="source-list">{sources}</ul></section>
<section class="card film" id="film"><h2 class="film-title">Watch the case</h2>
<video preload="none" controls playsinline aria-label="Narrated Scope 3 review film with English captions" poster="{poster}" {player_paths}>
<source src="{video}" type="video/mp4">
<track kind="captions" srclang="en" label="English" src="{captions}"></video>
<div class="utility">{transcript} · {watch} · {silent}</div></section>
<section class="card"><h2 class="film-title">Record a reading</h2><p>Independent practitioner review is pending. Record the edition, paragraph and facts behind your conclusion.</p>{template}</section></aside></div></main>
<footer class="footer wrap">{readme} · {coverage} · <a href="{repository_href}">GitHub repository</a></footer>
<script>{SCRIPT}</script></body></html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="check the repository HTML without writing")
    mode.add_argument("--standalone", type=Path, metavar="FILE", help="write release HTML with embedded media")
    parser.add_argument("--release-tag", default=RELEASE_TAG, help="tag used in portable document links")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.release_tag):
        parser.error("release tag must use letters, digits, dots, underscores or dashes")
    data = render(standalone=args.standalone is not None, release_tag=args.release_tag).encode("utf-8")
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != data:
            raise SystemExit("Explorer drift detected. Run python3 tools/explorer.py")
    else:
        output = args.standalone or OUTPUT
        output.parent.mkdir(exist_ok=True, parents=True)
        output.write_bytes(data)
    print("Verified public paragraph explorer for both June 2023 Standards.")


if __name__ == "__main__":
    main()

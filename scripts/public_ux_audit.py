#!/usr/bin/env python3
"""Non-deploying MkDocs public-site browser audit (includes before/after captures)."""
import argparse
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit
import yaml

PAGES = [
    "", "curriculum/", "elementary/", "elementary/unit_01/lesson_a/",
    "elementary/unit_01/lesson_b/", "elementary/unit_01/lesson_c/",
    "elementary/unit_01/practical_english/", "elementary/unit_02/lesson_a/",
    "elementary/unit_02/lesson_b/", "elementary/unit_02/lesson_c/",
    "elementary/unit_02/revise_and_check/", "elementary/unit_03/lesson_a/",
    "elementary/unit_03/lesson_b/", "elementary/unit_03/lesson_c/",
    "elementary/unit_03/practical_english/", "elementary/unit_04/lesson_a/",
    "elementary/unit_04/lesson_b/", "elementary/unit_04/lesson_c/",
    "elementary/unit_04/revise_and_check/", "elementary/unit_05/lesson_a/",
    "elementary/unit_05/lesson_b/", "elementary/unit_05/lesson_c/",
    "elementary/unit_05/practical_english/", "elementary/unit_06/lesson_a/", "elementary/unit_06/lesson_b/", "elementary/unit_06/lesson_c/", "elementary/unit_06/revise_and_check/",
    "elementary/unit_07/lesson_a/", "elementary/unit_07/lesson_b/", "elementary/unit_07/lesson_c/", "elementary/unit_07/practical_english/",
    "elementary/unit_08/lesson_a/", "elementary/unit_08/lesson_b/", "elementary/unit_08/lesson_c/", "elementary/unit_08/revise_and_check/",
    "elementary/unit_09/lesson_a/", "elementary/unit_09/lesson_b/", "elementary/unit_09/lesson_c/", "elementary/unit_09/practical_english/",
    "elementary/unit_10/lesson_a/", "elementary/unit_10/lesson_b/", "elementary/unit_10/lesson_c/", "elementary/unit_10/revise_and_check/",
    "elementary/unit_11/lesson_a/", "elementary/unit_11/lesson_b/", "elementary/unit_11/lesson_c/", "elementary/unit_11/practical_english/",
    "elementary/unit_12/lesson_a/", "elementary/unit_12/lesson_b/", "elementary/unit_12/lesson_c/", "elementary/unit_12/revise_and_check/",
    "pre_intermediate/", "pre_intermediate/unit_01/lesson_a/", "pre_intermediate/unit_01/lesson_b/", "pre_intermediate/unit_01/lesson_c/", "pre_intermediate/unit_01/practical_english/", "pre_intermediate/unit_02/lesson_a/", "pre_intermediate/unit_02/lesson_b/", "pre_intermediate/unit_02/lesson_c/", "pre_intermediate/unit_02/revise_and_check/", "pre_intermediate/unit_03/lesson_a/", "pre_intermediate/unit_03/lesson_b/", "pre_intermediate/unit_03/lesson_c/", "pre_intermediate/unit_03/practical_english/", "pre_intermediate/unit_04/lesson_a/", "pre_intermediate/unit_04/lesson_b/", "pre_intermediate/unit_04/lesson_c/", "pre_intermediate/unit_04/revise_and_check/", "pre_intermediate/unit_05/lesson_a/", "pre_intermediate/unit_05/lesson_b/", "pre_intermediate/unit_05/lesson_c/", "pre_intermediate/unit_05/practical_english/", "pre_intermediate/unit_06/lesson_a/", "pre_intermediate/unit_06/lesson_b/", "pre_intermediate/unit_06/lesson_c/", "pre_intermediate/unit_06/revise_and_check/", "pre_intermediate/unit_07/lesson_a/", "pre_intermediate/unit_07/lesson_b/", "pre_intermediate/unit_07/lesson_c/", "pre_intermediate/unit_07/practical_english/", "pre_intermediate/unit_08/lesson_a/", "pre_intermediate/unit_08/lesson_b/", "pre_intermediate/unit_08/lesson_c/", "pre_intermediate/unit_08/revise_and_check/", "pre_intermediate/unit_09/lesson_a/", "pre_intermediate/unit_09/lesson_b/", "pre_intermediate/unit_09/lesson_c/", "pre_intermediate/unit_09/practical_english/", "pre_intermediate/unit_10/lesson_a/", "pre_intermediate/unit_10/lesson_b/", "pre_intermediate/unit_10/lesson_c/", "pre_intermediate/unit_10/revise_and_check/", "pre_intermediate/unit_11/lesson_a/", "pre_intermediate/unit_11/lesson_b/", "pre_intermediate/unit_11/lesson_c/", "intermediate/", "intermediate_plus/",
    "pre_intermediate/unit_11/practical_english/", "pre_intermediate/unit_12/lesson_a/",
    "pre_intermediate/unit_12/lesson_b/", "pre_intermediate/unit_12/lesson_c/",
    "pre_intermediate/unit_12/revise_and_check/",
    "upper_intermediate/", "advanced/", "advanced_plus/", "reference/",
    "reference/verb-forms/", "reference/everyday-vocabulary/",
    "reference/grammar-rules/", "reference/phrasal-verbs/",
    "reference/collocations/", "reference/useful-expressions/",
    "reference/confusing-words/", "reference/numbers-dates/",
]
PAGES.extend(['intermediate/unit_01/lesson_a/', 'intermediate/unit_01/lesson_b/', 'intermediate/unit_01/practical_english/', 'intermediate/unit_02/lesson_a/', 'intermediate/unit_02/lesson_b/', 'intermediate/unit_02/revise_and_check/', 'intermediate/unit_03/lesson_a/', 'intermediate/unit_03/lesson_b/', 'intermediate/unit_03/practical_english/'])
CAPTURE = {"elementary/unit_12/revise_and_check/", "elementary/unit_12/lesson_c/", "elementary/unit_12/lesson_b/", "elementary/unit_12/lesson_a/", "elementary/unit_11/practical_english/", "elementary/unit_11/lesson_c/", "elementary/unit_11/lesson_b/", "elementary/unit_11/lesson_a/", "elementary/unit_10/revise_and_check/", "elementary/unit_10/lesson_c/", "elementary/unit_10/lesson_b/", "elementary/unit_10/lesson_a/", "elementary/unit_09/practical_english/", "elementary/unit_09/lesson_c/", "elementary/unit_09/lesson_b/", "elementary/unit_09/lesson_a/", "elementary/unit_08/revise_and_check/", "elementary/unit_08/lesson_c/", "elementary/unit_08/lesson_b/", "elementary/unit_08/lesson_a/", "elementary/unit_07/practical_english/", "elementary/unit_07/lesson_c/", "elementary/unit_07/lesson_b/", "elementary/unit_07/lesson_a/", "elementary/unit_06/revise_and_check/", "elementary/unit_06/lesson_c/", "elementary/unit_06/lesson_b/", "elementary/unit_06/lesson_a/", "elementary/unit_05/practical_english/", "elementary/unit_05/lesson_c/", "elementary/unit_05/lesson_b/", "elementary/unit_05/lesson_a/", "elementary/unit_04/revise_and_check/", "elementary/unit_04/lesson_c/", "elementary/unit_04/lesson_b/", "elementary/unit_04/lesson_a/", "elementary/unit_01/lesson_a/", "elementary/unit_01/lesson_b/", "elementary/unit_01/lesson_c/", "", "curriculum/", "elementary/", "reference/", "reference/grammar-rules/", "intermediate/", "elementary/unit_01/practical_english/", "elementary/unit_02/lesson_a/", "elementary/unit_02/lesson_b/", "elementary/unit_02/lesson_c/", "elementary/unit_02/revise_and_check/", "elementary/unit_03/lesson_a/", "elementary/unit_03/lesson_b/", "elementary/unit_03/lesson_c/", "elementary/unit_03/practical_english/"}
CAPTURE.update({'intermediate/unit_03/practical_english/', 'intermediate/unit_02/lesson_b/', 'intermediate/unit_02/lesson_a/', 'intermediate/unit_02/revise_and_check/', 'intermediate/unit_03/lesson_a/', 'intermediate/unit_01/lesson_a/', 'intermediate/unit_03/lesson_b/', 'intermediate/unit_01/practical_english/', 'intermediate/unit_01/lesson_b/'})
CAPTURE.update({"pre_intermediate/unit_11/practical_english/", "pre_intermediate/unit_12/lesson_a/", "pre_intermediate/unit_12/lesson_b/", "pre_intermediate/unit_12/lesson_c/", "pre_intermediate/unit_12/revise_and_check/"})
CAPTURE.update({"pre_intermediate/unit_11/lesson_b/", "pre_intermediate/unit_11/lesson_c/", "pre_intermediate/unit_11/lesson_a/", "pre_intermediate/unit_10/lesson_c/", "pre_intermediate/unit_10/revise_and_check/", "pre_intermediate/unit_10/lesson_b/", "pre_intermediate/unit_10/lesson_a/", "pre_intermediate/", "pre_intermediate/unit_01/lesson_a/", "pre_intermediate/unit_01/lesson_b/", "pre_intermediate/unit_01/lesson_c/", "pre_intermediate/unit_01/practical_english/", "pre_intermediate/unit_02/lesson_a/", "pre_intermediate/unit_02/lesson_b/", "pre_intermediate/unit_02/lesson_c/", "pre_intermediate/unit_02/revise_and_check/", "pre_intermediate/unit_03/lesson_a/", "pre_intermediate/unit_03/lesson_b/", "pre_intermediate/unit_03/lesson_c/", "pre_intermediate/unit_03/practical_english/", "pre_intermediate/unit_04/lesson_a/", "pre_intermediate/unit_04/lesson_b/", "pre_intermediate/unit_04/lesson_c/", "pre_intermediate/unit_04/revise_and_check/", "pre_intermediate/unit_05/lesson_a/", "pre_intermediate/unit_05/lesson_b/", "pre_intermediate/unit_05/lesson_c/", "pre_intermediate/unit_05/practical_english/", "pre_intermediate/unit_06/lesson_a/", "pre_intermediate/unit_06/lesson_b/", "pre_intermediate/unit_06/lesson_c/", "pre_intermediate/unit_06/revise_and_check/", "pre_intermediate/unit_07/lesson_a/", "pre_intermediate/unit_07/lesson_b/", "pre_intermediate/unit_07/lesson_c/", "pre_intermediate/unit_07/practical_english/", "pre_intermediate/unit_08/lesson_a/", "pre_intermediate/unit_08/lesson_b/", "pre_intermediate/unit_08/lesson_c/", "pre_intermediate/unit_08/revise_and_check/", "pre_intermediate/unit_09/lesson_a/", "pre_intermediate/unit_09/lesson_b/", "pre_intermediate/unit_09/lesson_c/", "pre_intermediate/unit_09/practical_english/"})
SIZES = [("desktop-light", 1440, 900, "default"),
         ("desktop-dark", 1440, 900, "slate"),
         ("mobile-light", 390, 844, "default"),
         ("mobile-dark", 390, 844, "slate")]

def navigation_routes(nav):
    """Return the directory URLs of all Markdown pages registered in MkDocs."""
    if isinstance(nav, str):
        if not nav.endswith(".md") or urlsplit(nav).scheme:
            raise ValueError(f"Unexpected navigation entry: {nav}")
        yield nav.removesuffix("index.md") if nav == "index.md" or nav.endswith("/index.md") else nav.removesuffix(".md") + "/"
    elif isinstance(nav, list):
        for item in nav:
            yield from navigation_routes(item)
    elif isinstance(nav, dict):
        for item in nav.values():
            yield from navigation_routes(item)


def validate_audit_coverage(nav, pages, capture):
    """Fail before browser launch if any navigable page is omitted or duplicated."""
    expected = set(navigation_routes(nav))
    actual = set(pages)
    missing, unexpected = expected - actual, actual - expected
    if missing or unexpected or len(actual) != len(pages) or not set(capture) <= actual:
        raise ValueError(
            f"UX coverage mismatch: missing={sorted(missing)}, unexpected={sorted(unexpected)}, "
            f"duplicate_routes={len(pages)-len(actual)}, unaudited_captures={sorted(set(capture)-actual)}"
        )


def main():
    from playwright.sync_api import sync_playwright
    config = yaml.safe_load((Path(__file__).resolve().parents[1] / "mkdocs.yml").read_text(encoding="utf-8"))
    validate_audit_coverage(config["nav"], PAGES, CAPTURE)
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8765/")
    parser.add_argument("--before-url", default="http://127.0.0.1:8766/")
    parser.add_argument("--output", default="ux-audit")
    args=parser.parse_args()
    output=Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    problems=[]
    results=[]
    rendered_pages={}
    article_links=[]
    checked_links=0
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(headless=True,args=["--no-sandbox"])
        for label, width, height, scheme in SIZES:
            context=browser.new_context(viewport={"width":width,"height":height},
                                        is_mobile=width<500, has_touch=width<500)
            page=context.new_page()
            for path in PAGES:
                response=page.goto(args.base_url+path,wait_until="domcontentloaded",timeout=25000)
                page.evaluate("(scheme)=>document.body.setAttribute('data-md-color-scheme',scheme)",scheme)
                # Allow the Material palette transition to settle before checking
                # the page or taking evidentiary screenshots.
                page.wait_for_timeout(350)
                if not response or response.status != 200:
                    problems.append(f"{label} {path}: non-200 response")
                    continue
                details=page.evaluate("""() => {
                    let article=document.querySelector('article');
                    let tables=[...document.querySelectorAll('article table')];
                    let images=[...document.querySelectorAll('article img')];
                    let canScroll=table=>{
                        if(table.getBoundingClientRect().width<=innerWidth+2) return true;
                        let p=table.parentElement;
                        while(p && p!==document.body){
                            let s=getComputedStyle(p);
                            if(p.scrollWidth>p.clientWidth+2&&['auto','scroll'].includes(s.overflowX)){
                                p.scrollLeft=75;
                                let ok=p.scrollLeft>0;
                                p.scrollLeft=0;
                                return ok;
                            }
                            p=p.parentElement;
                        }
                        return false;
                    };
                    return {
                        h1:document.querySelectorAll('article h1').length,
                        width:document.documentElement.scrollWidth,
                        viewport:innerWidth,
                        tables:tables.length,
                        invalidTables:tables.filter(t=>!canScroll(t)).length,
                        missingAlt:images.filter(i=>!i.getAttribute('alt')).length,
                        missingImages:images.filter(i=>!i.complete || !i.naturalWidth).length,
                        internalLeaks:/editorial draft|not approved|development branch|pull request|asset_sha256/i.test(article?.innerText||''),
                        headingCount:document.querySelectorAll('article h2').length
                    };
                }""")
                if details["h1"]!=1: problems.append(f"{label} {path}: H1 count {details['h1']}")
                if details["width"]>details["viewport"]+3: problems.append(f"{label} {path}: global overflow")
                if details["invalidTables"]: problems.append(f"{label} {path}: non-scrollable wide tables")
                if details["missingImages"] or details["missingAlt"]: problems.append(f"{label} {path}: missing image or alt")
                if details["internalLeaks"]: problems.append(f"{label} {path}: internal editorial text visible")
                if label == "desktop-light":
                    # Capture resolved article URLs and all element IDs on the
                    # actual served pages; check once after collecting all pages.
                    rendered = page.evaluate("""() => ({
                        ids: [...document.querySelectorAll('[id]')].map(el => el.id),
                        links: [...document.querySelectorAll('article a[href]')].map(el => el.href)
                    })""")
                    rendered_pages[urlsplit(page.url).path] = set(rendered["ids"])
                    article_links.extend((page.url, href) for href in rendered["links"])
                if path in CAPTURE:
                    slug=path.strip("/").replace("/","-") or "home"
                    page.screenshot(path=str(output/f"after-{slug}-{label}.png"),full_page=(slug in {"home","elementary","reference","intermediate"}))
                pre_intermediate_target = {
                    "pre_intermediate/unit_01/lesson_a/": ("When ·", "pre-intermediate-question-pattern"),
                    "pre_intermediate/unit_01/lesson_b/": ("washes, watches, fixes", "pre-intermediate-spelling-chart"),
                    "pre_intermediate/unit_01/lesson_c/": ("Lamp", "pre-intermediate-location-map"),
                    "pre_intermediate/unit_01/practical_english/": ("Confirm and close", "pre-intermediate-reception-call"),
                    "pre_intermediate/unit_02/lesson_a/": ("09:00 · Station", "pre-intermediate-past-timeline"),
                    "pre_intermediate/unit_02/lesson_b/": ("15:15 · Photo moment", "pre-intermediate-past-continuous-timeline"),
                    "pre_intermediate/unit_02/lesson_c/": ("17:20 · Then", "pre-intermediate-narrative-timeline"),
                    "pre_intermediate/unit_02/revise_and_check/": ("Review map · Skill", "pre-intermediate-review-map"),
                    "pre_intermediate/unit_03/lesson_a/": ("AX 318", "pre-intermediate-airport-notice"),
                    "pre_intermediate/unit_03/lesson_b/": ("09:00 · Library", "pre-intermediate-calendar"),
                    "pre_intermediate/unit_03/lesson_c/": ("Object relative", "pre-intermediate-relative-clause"),
                    "pre_intermediate/unit_03/practical_english/": ("Starter · Tomato soup", "pre-intermediate-restaurant-menu"),
                    "pre_intermediate/unit_04/lesson_a/": ("Task at 10:40", "pre-intermediate-progress-board"),
                    "pre_intermediate/unit_04/lesson_b/": ("Recorded detail", "pre-intermediate-shopping-notes"),
                    "pre_intermediate/unit_04/lesson_c/": ("Weekend account", "pre-intermediate-weekend-notes"),
                    "pre_intermediate/unit_04/revise_and_check/": ("Craft day status", "pre-intermediate-craft-day-status"),
                    "pre_intermediate/unit_05/lesson_a/": ("Journey estimates", "pre-intermediate-journey-estimates"),
                    "pre_intermediate/unit_05/lesson_b/": ("Saturday visitor board", "pre-intermediate-visitor-board"),
                    "pre_intermediate/unit_05/lesson_c/": ("Workshop supply board", "pre-intermediate-workshop-supply-board"),
                    "pre_intermediate/unit_05/practical_english/": ("Practice purchase record", "pre-intermediate-return-record"),
                    "pre_intermediate/unit_06/lesson_a/": ("Practice forecast evidence", "pre-intermediate-forecast-evidence"),
                    "pre_intermediate/unit_06/lesson_b/": ("Practice agreement status", "pre-intermediate-agreement-status"),
                    "pre_intermediate/unit_06/lesson_c/": ("Practice time viewpoint", "pre-intermediate-time-viewpoint"),
                    "pre_intermediate/unit_06/revise_and_check/": ("Practice venue record", "pre-intermediate-venue-record"),
                    "pre_intermediate/unit_07/lesson_a/": ("Practice preparation record", "pre-intermediate-first-day-record"),
                    "pre_intermediate/unit_07/lesson_b/": ("Practice activity board", "pre-intermediate-activity-board"),
                    "pre_intermediate/unit_07/lesson_c/": ("Practice induction notice", "pre-intermediate-induction-notice"),
                    "pre_intermediate/unit_07/practical_english/": ("Practice communication note", "pre-intermediate-pharmacy-note"),
                    "pre_intermediate/unit_08/lesson_a/": ("Practice decision board", "pre-intermediate-decision-board"),
                    "pre_intermediate/unit_08/lesson_b/": ("Practice contingency board", "pre-intermediate-contingency-board"),
                    "pre_intermediate/unit_08/lesson_c/": ("Practice ownership record", "pre-intermediate-ownership-record"),
                    "pre_intermediate/unit_08/revise_and_check/": ("Practice repair-club record", "pre-intermediate-repair-club-record"),
                    "pre_intermediate/unit_09/lesson_a/": ("Practice exhibit board", "pre-intermediate-exhibit-board"),
                    "pre_intermediate/unit_09/lesson_b/": ("Character timeline", "pre-intermediate-character-timeline"),
                    "pre_intermediate/unit_09/lesson_c/": ("Festival biography record", "pre-intermediate-festival-biography"),
                    "pre_intermediate/unit_10/lesson_a/": ("Practice route", "pre-intermediate-sport-route"),
                    "pre_intermediate/unit_10/lesson_b/": ("Requested action", "pre-intermediate-preparation-board"),
                    "pre_intermediate/unit_10/lesson_c/": ("Practice exhibit", "pre-intermediate-exhibit-passive"),
                    "pre_intermediate/unit_10/revise_and_check/": ("Practice centre record", "pre-intermediate-centre-review"),
                    "pre_intermediate/unit_11/lesson_a/": ("Practice learning record", "pre-intermediate-learning-memory"),
                    "pre_intermediate/unit_11/lesson_b/": ("Practice decision record", "pre-intermediate-decision-record"),
                    "pre_intermediate/unit_11/lesson_c/": ("Practice profile record", "pre-intermediate-profile-record"),
                    "pre_intermediate/unit_11/practical_english/": ("Practice call record", "pre-intermediate-call-record"),
                    "pre_intermediate/unit_12/lesson_a/": ("Practice event timeline", "pre-intermediate-event-timeline"),
                    "pre_intermediate/unit_12/lesson_b/": ("Practice message record", "pre-intermediate-message-record"),
                    "pre_intermediate/unit_12/lesson_c/": ("Practice question map", "pre-intermediate-question-map"),
                    "pre_intermediate/unit_12/revise_and_check/": ("Practice workshop record", "pre-intermediate-workshop-record"),
                }.get(path)
                if pre_intermediate_target:
                    marker, slug = pre_intermediate_target
                    # Filter the map by distinctive cells, not by HTML whitespace.
                    if path == "pre_intermediate/unit_01/lesson_c/":
                        pattern = page.locator("article table").filter(has_text="Lamp").filter(has_text="Window").filter(has_text="Chair").filter(has_text="Table")
                    else:
                        pattern = page.locator("article table").filter(has_text=marker)
                    if pattern.count() != 1:
                        problems.append(f"{label} {path}: expected one {slug} table")
                    else:
                        pattern.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = pattern.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: {slug} not fully visible")
                        else:
                            pattern.screenshot(path=str(output/f"{slug}-{label}.png"))
                if path == "pre_intermediate/unit_09/practical_english/":
                    street_map = page.locator('article img[src*="street_network.svg"]')
                    if street_map.count() != 1:
                        problems.append(f"{label} {path}: expected one pre-intermediate-street-map image")
                    else:
                        street_map.evaluate("(img) => img.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = street_map.evaluate("(img) => { const r = img.getBoundingClientRect(); return img.complete && img.naturalWidth > 0 && !!img.getAttribute('alt') && r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: pre-intermediate-street-map not fully visible")
                        else:
                            street_map.screenshot(path=str(output/f"pre-intermediate-street-map-{label}.png"))
                # Capture the teaching diagrams themselves, not just the page header.
                diagram = {
                    "elementary/unit_01/lesson_a/": ("be_subject_map.svg", "be-subject-map"),
                    "elementary/unit_01/lesson_b/": ("be_negative_questions.svg", "be-question-map"),
                    "elementary/unit_01/lesson_c/": ("possessive_owner_map.svg", "possessive-map"),
                    "elementary/unit_02/lesson_c/": ("instructions_suggestions.svg", "instruction-map"),
                    "elementary/unit_03/practical_english/": ("coffee_time_clocks.svg", "clock-explainer"),
                    "elementary/unit_04/lesson_a/": ("family_relationships.svg", "family-map"),
                }.get(path)
                if diagram:
                    file, slug = diagram
                    target = page.locator(f'article img[src*="{file}"]')
                    if target.count() != 1:
                        problems.append(f"{label} {path}: expected one {file} explainer")
                    else:
                        target.screenshot(path=str(output/f"{slug}-{label}.png"))
                if path == "elementary/unit_04/lesson_c/":
                    timetable = page.locator("article table").filter(has_text="Check the noticeboard")
                    if timetable.count() != 1:
                        problems.append(f"{label} {path}: expected one frequency timetable")
                    else:
                        # Capture the compact table itself in each viewport.
                        timetable.screenshot(path=str(output/f"frequency-timetable-{label}.png"))
                if path == "elementary/unit_05/lesson_a/":
                    chart = page.locator("article table").filter(has_text="take photos; make a poster")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one volunteer skill chart")
                    else:
                        chart.screenshot(path=str(output/f"volunteer-skill-chart-{label}.png"))
                if path == "elementary/unit_05/lesson_b/":
                    for phrase, slug in [
                        ("Lina starts moving chairs.", "continuous-timeline"),
                        ("A printer is making a noise.", "live-action-chart"),
                    ]:
                        chart = page.locator("article table").filter(has_text=phrase)
                        if chart.count() != 1:
                            problems.append(f"{label} {path}: expected one {slug}")
                        else:
                            chart.screenshot(path=str(output/f"{slug}-{label}.png"))
                if path == "elementary/unit_05/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Maya walks to class.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one usual-versus-current diary")
                    else:
                        chart.screenshot(path=str(output/f"routine-current-diary-{label}.png"))
                if path == "elementary/unit_05/practical_english/":
                    chart = page.locator("article table").filter(has_text="Rain jacket")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one clothes-shop stock and price display")
                    else:
                        # The teaching display must be fully visible in a single
                        # mobile view. Center it before taking evidence to avoid
                        # capturing a different scroll position on narrow screens.
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: clothes-shop display not fully visible in viewport")
                        else:
                            chart.screenshot(path=str(output/f"clothes-shop-display-{label}.png"))
                if path == "elementary/unit_06/lesson_b/":
                    chart = page.locator("article table").filter(has_text="19 June").filter(has_text="Friday position")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one ordinal-Friday calendar")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: ordinal-Friday calendar not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"ordinal-friday-calendar-{label}.png"))
                if path == "elementary/unit_06/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Leo is a musician.").filter(has_text="Leo is playing the piano.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one be/do meaning chart")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: be/do meaning chart not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"be-do-meaning-chart-{label}.png"))
                if path == "elementary/unit_07/practical_english/":
                    route = page.locator('article img[src*="directions_map.svg"]')
                    if route.count() != 1:
                        problems.append(f"{label} {path}: expected one walking map")
                    else:
                        route.evaluate("(img) => img.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = route.evaluate("(img) => { const r = img.getBoundingClientRect(); return img.complete && img.naturalWidth > 0 && r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: walking map not fully visible")
                        else:
                            route.screenshot(path=str(output/f"directions-map-{label}.png"))
                if path == "elementary/unit_12/revise_and_check/":
                    chart = page.locator("article table").filter(has_text="Preparation board").filter(has_text="Train R4").filter(has_text="Train fare")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one exhibition preparation board")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: exhibition preparation board not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"exhibition-preparation-board-{label}.png"))
                if path == "elementary/unit_12/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Confirmed information").filter(has_text="Saturdays, 10:00").filter(has_text="exact date unknown")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one volunteer interview notes")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: volunteer interview notes not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"volunteer-interview-notes-{label}.png"))
                if path == "elementary/unit_12/lesson_b/":
                    chart = page.locator("article table").filter(has_text="Visits in the club log").filter(has_text="Pine Lake, 8 May").filter(has_text="June so far: unknown")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one club visit log")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: club visit log not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"club-visit-log-{label}.png"))
                if path == "elementary/unit_12/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Confirmed information up to now").filter(has_text="Film: 2 views").filter(has_text="Guide: unknown")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one club preparation board")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: club preparation board not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"club-preparation-board-{label}.png"))
                if path == "elementary/unit_11/practical_english/":
                    chart = page.locator("article table").filter(has_text="Airport Express").filter(has_text="Bus A7").filter(has_text="Bus B2 + C5")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one airport transport board")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: airport transport board not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"airport-transport-board-{label}.png"))
                if path == "elementary/unit_11/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Blue phone").filter(has_text="Shared computer").filter(has_text="Events folder")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one digital notice inventory")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: digital notice inventory not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"digital-notice-{label}.png"))
                if path == "elementary/unit_11/lesson_b/":
                    chart = page.locator("article table").filter(has_text="Painting workshop").filter(has_text="Art supplies box").filter(has_text="$24 total")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one gift choice table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: gift choice table not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"gift-choices-{label}.png"))
                if path == "elementary/unit_11/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Moment").filter(has_text="Jo arrives early").filter(has_text="finish on time")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one workshop observation table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: workshop observation table not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"workshop-observations-{label}.png"))
                if path == "elementary/unit_10/revise_and_check/":
                    chart = page.locator("article table").filter(has_text="Elm Museum").filter(has_text="Orchard Tower").filter(has_text="1,600 visitors")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one fictional venue comparison")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: venue comparison not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"review-9-10-venues-{label}.png"))
                if path == "elementary/unit_10/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Possible prediction").filter(has_text="Only three cups")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one prediction evidence table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: prediction evidence table not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"prediction-evidence-{label}.png"))
                if path == "elementary/unit_10/lesson_b/":
                    chart = page.locator("article table").filter(has_text="Proposed activities").filter(has_text="17:00 train")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one weekend plan table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: weekend plan not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"weekend-plan-{label}.png"))
                if path == "elementary/unit_10/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Cedar").filter(has_text="Maple").filter(has_text="32 m")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one superlative comparison table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: superlative comparison table not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"superlative-buildings-{label}.png"))
                if path == "elementary/unit_09/practical_english/":
                    chart = page.locator("article table").filter(has_text="Mushroom rice").filter(has_text="Apple cake").filter(has_text="$9.50")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one original menu")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: original menu not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"restaurant-menu-{label}.png"))
                if path == "elementary/unit_09/lesson_c/":
                    chart = page.locator("article table").filter(has_text="East Library").filter(has_text="West Library").filter(has_text="12,500")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one comparative data table")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: comparative data table not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"comparative-data-{label}.png"))
                if path == "elementary/unit_09/lesson_b/":
                    chart = page.locator("article table").filter(has_text="Four 500 mL bottles").filter(has_text="One open box")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one stock inventory")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: stock inventory not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"stock-inventory-{label}.png"))
                if path == "elementary/unit_09/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Two apples").filter(has_text="No milk")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one food inventory")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: food inventory not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"food-inventory-{label}.png"))
                if path == "elementary/unit_08/revise_and_check/":
                    chart = page.locator("article table").filter(has_text="Six chairs").filter(has_text="Three posters")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one before/after inventory")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: before/after inventory not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"review-7-8-inventory-{label}.png"))
                if path == "elementary/unit_08/lesson_c/":
                    diagram = page.locator('article img[src*="room_position_movement.svg"]')
                    if diagram.count() != 1:
                        problems.append(f"{label} {path}: expected one position/movement diagram")
                    else:
                        diagram.evaluate("(img) => img.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = diagram.evaluate("(img) => { const r = img.getBoundingClientRect(); return img.complete && img.naturalWidth > 0 && r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: position/movement diagram not fully visible")
                        else:
                            diagram.screenshot(path=str(output/f"room-position-movement-{label}.png"))
                if path == "elementary/unit_08/lesson_b/":
                    chart = page.locator("article table").filter(has_text="One sofa, two armchairs").filter(has_text="One desk, zero chairs")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one room inventory")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: room inventory not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"room-inventory-{label}.png"))
                if path == "elementary/unit_08/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Lina remembers it on the desk.").filter(has_text="The group finds it on the shelf.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one inquiry evidence timeline")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: inquiry evidence timeline not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"inquiry-evidence-timeline-{label}.png"))
                if path == "elementary/unit_07/lesson_c/":
                    chart = page.locator("article table").filter(has_text="Maya got a message.").filter(has_text="She got home.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one irregular-event timeline")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: irregular-event timeline not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"irregular-event-timeline-{label}.png"))
                if path == "elementary/unit_07/lesson_b/":
                    chart = page.locator("article table").filter(has_text="Ana checked the message.").filter(has_text="She arrived at the correct place.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one past-event timeline")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: past-event timeline not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"past-event-timeline-{label}.png"))
                if path == "elementary/unit_07/lesson_a/":
                    chart = page.locator("article table").filter(has_text="Lina was at the club.").filter(has_text="Lina is at home.")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one past-present snapshot comparison")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: past-present snapshot display not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"past-present-snapshot-{label}.png"))
                if path == "elementary/unit_06/revise_and_check/":
                    chart = page.locator("article table").filter(has_text="Fri 5 June, 5 p.m.").filter(has_text="Chess club")
                    if chart.count() != 1:
                        problems.append(f"{label} {path}: expected one fictional June review schedule")
                    else:
                        chart.evaluate("(table) => table.scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'})")
                        page.wait_for_timeout(350)
                        fits = chart.evaluate("(table) => { const r = table.getBoundingClientRect(); return r.left >= -1 && r.right <= innerWidth + 1 && r.top >= 56 && r.bottom <= innerHeight + 1; }")
                        if not fits:
                            problems.append(f"{label} {path}: review schedule not fully visible")
                        else:
                            chart.screenshot(path=str(output/f"review-5-6-schedule-{label}.png"))
                results.append({"path":path,"viewport":label,**details})
            context.close()
        # Check browser-resolved local article links and fragments, including
        # Markdown heading permalinks. External sites are outside this local audit.
        link_context=browser.new_context()
        target_page=link_context.new_page()
        origin=urlsplit(args.base_url)
        for source, href in article_links:
            target=urlsplit(href)
            if (target.scheme, target.netloc) != (origin.scheme, origin.netloc):
                continue
            checked_links += 1
            ids=rendered_pages.get(target.path)
            if ids is None:
                # Follow redirects and permit legitimate locally linked assets
                # or unlisted pages. Fetch the target only if not already audited.
                try:
                    response=target_page.goto(href.split("#", 1)[0],wait_until="domcontentloaded",timeout=25000)
                    if not response or response.status != 200:
                        problems.append(f"broken article link: {source} -> {href}")
                        continue
                    ids=set(target_page.evaluate("() => [...document.querySelectorAll('[id]')].map(el => el.id)"))
                    rendered_pages[target.path]=ids
                except Exception as error:
                    problems.append(f"article link unavailable: {source} -> {href}: {error}")
                    continue
            if target.fragment and unquote(target.fragment) not in ids:
                problems.append(f"missing article anchor: {source} -> {href}")
        link_context.close()
        # Baseline captures on the original main branch, independently built and served.
        context=browser.new_context(viewport={"width":1440,"height":900})
        page=context.new_page()
        for path in ["","curriculum/","elementary/","reference/","intermediate/"]:
            response=page.goto(args.before_url+path,wait_until="domcontentloaded",timeout=25000)
            if response and response.status==200:
                slug=path.strip("/").replace("/","-") or "home"
                page.screenshot(path=str(output/f"before-{slug}-desktop-light.png"),full_page=True)
        context.close()
        # Check keyboard navigation and an accessible details control.
        context=browser.new_context(viewport={"width":1440,"height":900})
        page=context.new_page()
        page.goto(args.base_url+"elementary/unit_01/lesson_a/",wait_until="domcontentloaded")
        page.keyboard.press("Tab")
        focused=page.evaluate("document.activeElement?.tagName")
        if focused not in ("A","BUTTON","INPUT","SUMMARY"):
            problems.append(f"Keyboard Tab focus unexpected: {focused}")
        panel=page.locator("article details").first
        if panel.count():
            panel.locator("summary").focus()
            page.keyboard.press("Enter")
            if not panel.evaluate("(el)=>el.open"): problems.append("Keyboard Enter did not open solution panel")
        page.goto(args.base_url+"reference/",wait_until="domcontentloaded")
        for slug in ["verb-forms","everyday-vocabulary","grammar-rules","phrasal-verbs",
                     "collocations","useful-expressions","confusing-words","numbers-dates"]:
            if page.locator(f'article a[href*="{slug}"]').count()==0:
                problems.append(f"Quick Reference category link missing: {slug}")
        context.close()
        browser.close()
    (output/"report.json").write_text(json.dumps({"pages":len(PAGES),"checks":len(results),
                         "results":results,"article_links_checked":checked_links,"problems":problems},indent=2),encoding="utf-8")
    print(f"Audited {len(PAGES)} pages across four screen/theme combinations: {len(results)} cases")
    print(f"Checked {checked_links} rendered local article links and anchors")
    for problem in problems: print("AUDIT ERROR:",problem)
    if problems: raise SystemExit(1)

if __name__ == "__main__":
    main()


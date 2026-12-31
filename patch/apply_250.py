"""Update the Lumi showcase copy for Lumi's 250 languages and 48-lesson courses."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "index.html"
CSS = ROOT / "src" / "style.css"

NEW_NAMES = [
    "Tiv", "Kanuri", "Zarma", "Mossi", "Dagbani", "Kimbundu", "Lozi", "Venda",
    "Southern Ndebele", "Tigre", "Chhattisgarhi", "Rajasthani", "Santali", "Meitei",
    "Bodo", "Dogri", "Dhivehi", "Rohingya", "Sylheti", "Chittagonian", "Bashkir",
    "Chechen", "Udmurt", "Meadow Mari", "Komi", "Karelian", "Nenets", "Sakha",
    "Buryat", "Ossetian", "Abkhaz", "Kabardian", "Cherokee", "Lakota", "Cree",
    "Ojibwe", "Mohawk", "Mixtec", "K'iche'", "Tongan", "Fijian", "Gilbertese",
    "Chamorro", "Tuvaluan", "Rarotongan", "Venetian", "Neapolitan", "Lombard",
    "Rusyn", "Kashubian", "Fang", "Kituba", "Tshiluba", "Umbundu", "Chokwe",
    "Gikuyu", "Dholuo", "Maasai", "Tumbuka", "Herero", "Khoekhoe",
    "Mauritian Creole", "Krio", "Dyula", "Sranan Tongo", "Jamaican Patois",
    "Garifuna", "Kaqchikel", "Navajo", "Inuktitut", "Purépecha", "Zapotec",
    "Tok Pisin", "Bislama", "Nauruan", "Niuean", "Tokelauan", "Tahitian",
    "Maithili", "Awadhi", "Saraiki", "Balochi", "Newari", "Khasi", "Mizo",
    "Magahi", "Tulu", "Central Kurdish", "Ilocano", "Balinese", "Scots",
    "Low German", "Limburgish", "Walloon", "Norman", "Aragonese", "Swiss German",
    "Crimean Tatar", "Chuvash", "Romani",
]
assert len(NEW_NAMES) == 100, len(NEW_NAMES)

REPLACEMENTS = [
    (
        'content="Meet Lumi, the language learning app by Usman Reza. 150 language courses, 36 to 48 playful lessons each, and one friendly owl cheering you on."',
        'content="Meet Lumi, the language learning app by Usman Reza. 250 language courses, 48 playful lessons each, and one friendly owl cheering you on."',
    ),
    (
        "Lumi turns language learning into short, playful lessons. 150 languages. 36 to 48 lessons each. One friendly owl cheering you on.",
        "Lumi turns language learning into short, playful lessons. 250 languages. 48 lessons each. One friendly owl cheering you on.",
    ),
    (
        "              <li><strong>150</strong> languages</li>\n              <li><strong>36–48</strong> lessons each</li>",
        "              <li><strong>250</strong> languages</li>\n              <li><strong>48</strong> lessons each</li>",
    ),
    (
        '<section class="marquee" aria-label="A few of the 150 languages in Lumi">',
        '<section class="marquee" aria-label="A few of the 250 languages in Lumi">',
    ),
    (
        "Every Lumi course is built the same way: 36 lessons split into six parts of six. The newest 26 courses go deeper: 48 lessons in eight parts. Learn a little, practice out loud, pass the exam, and unlock what comes next.",
        "Every Lumi course is built the same way: 48 lessons split into eight parts of six. Learn a little, practice out loud, pass the exam, and unlock what comes next.",
    ),
    (
        '              <p class="stat__num"><span data-count="150">150</span></p>',
        '              <p class="stat__num"><span data-count="250">250</span></p>',
    ),
    (
        '              <p class="stat__num"><span data-count="36">36</span>–48</p>\n              <h3>lessons per course</h3>\n              <p>36 lessons in most courses. The newest 26 have 48.</p>',
        '              <p class="stat__num"><span data-count="48">48</span></p>\n              <h3>lessons per course</h3>\n              <p>Every course has 48 lessons in eight parts of six.</p>',
    ),
    (
        '              <p class="stat__num"><span data-count="6" data-suffix="–8">6–8</span></p>\n              <h3>parts of six</h3>',
        '              <p class="stat__num"><span data-count="8">8</span></p>\n              <h3>parts of six</h3>',
    ),
    (
        "              <h3>Six to eight parts. Six lessons each. One clear goal.</h3>",
        "              <h3>Eight parts. Six lessons each. One clear goal.</h3>",
    ),
    (
        '            <div class="unlock-bar__math" aria-label="6 parts of 6 lessons equals 36 lessons. 8 parts of 6 lessons equals 48 lessons.">\n              <span>6–8 parts</span><b>×</b><span>6 lessons</span><b>=</b><strong>36–48 lessons</strong>',
        '            <div class="unlock-bar__math" aria-label="8 parts of 6 lessons equals 48 lessons.">\n              <span>8 parts</span><b>×</b><span>6 lessons</span><b>=</b><strong>48 lessons</strong>',
    ),
    (
        "Clear the exam and Lumi celebrates. Six lessons down, 30 to go.",
        "Clear the exam and Lumi celebrates. Six lessons down, 42 to go.",
    ),
    (
        "One of the 150 languages is waiting for you. Tap a flag to see a sample greeting. Not the one you wanted? Tap another.",
        "One of the 250 languages is waiting for you. Tap a flag to see a sample greeting. Not the one you wanted? Tap another.",
    ),
    (
        '<p class="flag-stage__caption">Eight flags now. <strong>150 languages</strong> in Lumi.</p>',
        '<p class="flag-stage__caption">Eight flags now. <strong>250 languages</strong> in Lumi.</p>',
    ),
    (
        "<p>A language learning app by Usman Reza.<br />150 languages. One little owl.</p>",
        "<p>A language learning app by Usman Reza.<br />250 languages. One little owl.</p>",
    ),
]


def add_names(match):
    group = match.group(0)
    sep = '<i aria-hidden="true">✦</i>' if "aria-hidden" in group else "<i>✦</i>"
    added = ""
    for i, name in enumerate(NEW_NAMES):
        cls = ' class="is-outline"' if i % 2 == 1 else ""
        added += f"<span{cls}>{name}</span>{sep}"
    assert group.endswith("</div>"), group[-40:]
    return group[: -len("</div>")] + added + "</div>"


def main():
    html = HTML.read_text(encoding="utf-8")
    for old, new in REPLACEMENTS:
        count = html.count(old)
        if count != 1:
            sys.exit(f"Expected 1 match, found {count}: {old[:70]!r}")
        html = html.replace(old, new)

    html, groups = re.subn(
        r'<div class="marquee__group"[^>]*>.*?</div>', add_names, html, flags=re.S
    )
    if groups != 2:
        sys.exit(f"Expected 2 marquee groups, found {groups}")

    for bad in ("150", "36 to 48", "36–48", "6–8", "6 to 8", "Six to eight", "30 to go", "newest 26"):
        if bad in html:
            sys.exit(f"Old copy still present: {bad!r}")
    if html.count("250") != 9:
        sys.exit(f"Expected 9 uses of 250, found {html.count('250')}")
    HTML.write_text(html, encoding="utf-8")

    css = CSS.read_text(encoding="utf-8")
    old = "animation: marquee-scroll 104s linear infinite;"
    new = "animation: marquee-scroll 283s linear infinite;"
    if css.count(old) != 1:
        sys.exit("Marquee duration rule not found exactly once")
    CSS.write_text(css.replace(old, new), encoding="utf-8")
    print("Applied 250-language and 48-lesson update.")


if __name__ == "__main__":
    main()

"""Render an edited travel itinerary as a self-contained, public HTML file."""

import argparse
from datetime import date
from html import escape
import json
from pathlib import Path
import re
from string import Template
from urllib.parse import urlsplit

LABELS = {
    "en": {
        "daily": "Day by day", "climate": "Seasonal weather", "sources": "Sources",
        "checks": "Before you go", "week": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    },
    "zh-Hant": {
        "daily": "每日行程", "climate": "季節氣溫", "sources": "官方來源",
        "checks": "出發前再確認", "week": list("一二三四五六日"),
    },
    "ja": {
        "daily": "日別の旅程", "climate": "例年の気温", "sources": "公式情報",
        "checks": "出発前の確認", "week": list("月火水木金土日"),
    },
}


def text(value):
    if not isinstance(value, str):
        raise ValueError("Expected a text field")
    return escape(value)


def slug(value):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", value):
        raise ValueError("Use ASCII letters, numbers, underscores and hyphens in IDs")
    return value


def link(source):
    url = source["url"]
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Expected an HTTP(S) source without embedded credentials")
    return f'<a href="{text(url)}" target="_blank" rel="noopener noreferrer">{text(source["label"])}</a>'


def activity(item):
    parts = [f'<li><small>{text(item["time"])}</small><div><strong>{text(item["title"])}</strong>']
    if item["points"]:
        parts.append("<ul>" + "".join(f"<li>{text(point)}</li>" for point in item["points"]) + "</ul>")
    guide = item.get("guide")
    if guide:
        parts.append(f'<aside>{text(guide["tip"])}<details><summary>{text(guide["title"])}</summary>'
                     f'<p>{text(guide["story"])} {link(guide["source"])}</p></details></aside>')
    return "".join(parts) + "</div></li>"


def day_card(day, number, lang):
    labels = LABELS[lang]
    day_date = date.fromisoformat(day["date"])
    weekday = labels["week"][day_date.weekday()]
    label = f'{day_date.month}/{day_date.day}（{weekday}）'
    if lang == "en":
        label = f"{weekday} · {day_date.isoformat()}"
    parts = [f'<details class="day" name="trip-days"><summary><small>DAY {number:02d} · {label}</small>'
             f'<strong>{text(day["city"])}</strong><span>{text(day["summary"])}</span></summary>']
    parts.append('<ol>' + "".join(activity(item) for item in day["items"]) + '</ol>')
    if day.get("climate"):
        parts.append(f'<p class="climate"><b>{labels["climate"]}</b>　{text(day["climate"])}</p>')
    if day["sources"]:
        parts.append(f'<div class="sources"><b>{labels["sources"]}</b>' + "".join(link(s) for s in day["sources"]) + '</div>')
    return "".join(parts) + "</details>"


def render(data):
    lang = data.get("lang", "zh-Hant")
    if lang not in LABELS:
        raise ValueError("Choose en, zh-Hant or ja")
    labels = LABELS[lang]
    days = data["days"]
    dates = [date.fromisoformat(day["date"]) for day in days]
    if not dates or dates != sorted(set(dates)):
        raise ValueError("Provide at least one day, sorted by date without duplicates")
    checks = data["checks"]
    ids = [slug(c["id"]) for c in checks]
    if len(ids) != len(set(ids)):
        raise ValueError("Checklist IDs must be unique")
    rows = [f'<label><input type="checkbox" data-key="{key}"><span><small>{text(c["when"])}</small>'
            f'{text(c["text"])}</span></label>' for key, c in zip(ids, checks)]
    template = Path(__file__).resolve().parents[1] / "assets" / "mobile.html"
    return Template(template.read_text(encoding="utf-8")).substitute(
        title=text(data["title"]), trip_id=slug(data["id"]), note=text(data["timeNote"]),
        lang=lang, daily=labels["daily"],
        period=f'{dates[0]} — {dates[-1]}' if len(days) > 1 else str(dates[0]),
        days="\n".join(day_card(day, n, lang) for n, day in enumerate(days, 1)),
        checks=(f'<section><h2>{labels["checks"]}</h2>' + "".join(rows) + "</section>") if rows else "")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html":
        parser.error("Output must have an .html extension")
    page = render(json.loads(args.data.read_text(encoding="utf-8")))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")

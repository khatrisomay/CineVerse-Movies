from __future__ import print_function

import json
import os
import re
import sys

try:
    from urllib.request import Request, urlopen
except ImportError:
    from urllib2 import Request, urlopen


BASE_URL = "https://www.themoviedb.org"
CONFIG_FILE = "tmdb_config.json"
VALID_PREFERENCES = {
    "today": "today",
    "day": "today",
    "trending_today": "today",
    "week": "this-week",
    "this_week": "this-week",
    "this-week": "this-week",
    "trending_week": "this-week",
}

HREF_PATTERN = re.compile(r'<a class="image" href="(?P<href>/((movie)|(tv))/[^"]+)" title="(?P<title>[^"]+)">')
MEDIA_TYPE_PATTERN = re.compile(r'data-media-type="(?P<media_type>movie|tv)"')
SCORE_PATTERN = re.compile(r'data-percent="(?P<score>\d+)"')
DATE_PATTERN = re.compile(r"<p>(?P<date>[^<]+)</p>")


def read_config(config_path):
    with open(config_path, "r") as file_obj:
        return json.load(file_obj)


def normalize_preference(raw_value):
    key = str(raw_value).strip().lower().replace(" ", "_")
    if key not in VALID_PREFERENCES:
        raise ValueError(
            "Unsupported preference '{0}'. Use one of: today, day, week, this_week.".format(raw_value)
        )
    return VALID_PREFERENCES[key]


def build_url(group, language):
    return "{0}/remote/panel?group={1}&language={2}&panel=trending_scroller".format(
        BASE_URL, group, language
    )


def fetch_html(url, timeout_seconds):
    request = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        },
    )
    response = urlopen(request, timeout=timeout_seconds)
    try:
        body = response.read()
    finally:
        response.close()
    return body.decode("utf-8", "replace")


def parse_cards(html):
    items = []
    raw_cards = html.split('<div class="card style_1">')[1:]
    for index, raw_card in enumerate(raw_cards, start=1):
        card_html = raw_card.split('<div class="hover ', 1)[0]
        href_match = HREF_PATTERN.search(card_html)
        media_type_match = MEDIA_TYPE_PATTERN.search(card_html)
        score_match = SCORE_PATTERN.search(card_html)
        date_match = DATE_PATTERN.search(card_html)

        if not href_match or not media_type_match:
            continue

        score_value = None
        if score_match:
            try:
                score_value = int(score_match.group("score"))
            except ValueError:
                score_value = None

        items.append(
            {
                "rank": index,
                "title": href_match.group("title"),
                "media_type": media_type_match.group("media_type"),
                "score_percent": score_value,
                "release_date": date_match.group("date").strip() if date_match else None,
                "url": BASE_URL + href_match.group("href"),
            }
        )
    return items


def format_label(group):
    return "today" if group == "today" else "this week"


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, CONFIG_FILE)

    if not os.path.exists(config_path):
        raise IOError("Config file not found: {0}".format(config_path))

    config = read_config(config_path)
    group = normalize_preference(config.get("preference", "today"))
    language = config.get("language", "en-US")
    limit = int(config.get("limit", 10))
    timeout_seconds = int(config.get("timeout_seconds", 20))

    html = fetch_html(build_url(group, language), timeout_seconds)
    items = parse_cards(html)[:limit]

    if not items:
        raise RuntimeError("No trending items were parsed from TMDb.")

    payload = {
        "preference": format_label(group),
        "language": language,
        "count": len(items),
        "items": items,
    }

    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("Error: {0}".format(exc), file=sys.stderr)
        sys.exit(1)

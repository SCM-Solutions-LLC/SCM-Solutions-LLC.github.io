"""Build or check the static TidyMapper move notices. No build step on Pages."""

import argparse
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
PAGES = [
    "guides", "pantry-organization", "closet-organization", "garage-organization",
    "fridge-organization", "under-sink-organization", "linen-closet-organization",
    "privacy", "terms", "security", "cookies", "accessibility", "affiliate-disclosure",
]
ROUTES = {"tidymap.html": "", "tidymaps/index.html": ""}
ROUTES.update({f"tidymaps/{page}.html": f"{page}.html" for page in PAGES})


def page_html(path):
    # The destination is fixed at generation time. Preserve referral tags,
    # share IDs and section anchors without accepting a destination in them.
    target = "https://tidymapper.com/" + path
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="no-referrer">
  <title>TidyMapper has moved</title>
  <link rel="canonical" href="{target}">
  <script>location.replace("{target}" + location.search + location.hash)</script>
  <noscript><meta http-equiv="refresh" content="0; url={target}"></noscript>
</head>
<body>
  <p>TidyMaps is now TidyMapper. <a href="{target}">Continue to TidyMapper</a>.</p>
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report missing or stale pages without writing")
    args = parser.parse_args()
    stale = []
    for source, destination in ROUTES.items():
        page = SITE / source
        expected = page_html(destination)
        if args.check:
            if not page.is_file() or page.read_text(encoding="utf-8") != expected:
                stale.append(source)
        else:
            page.parent.mkdir(exist_ok=True)
            page.write_text(expected, encoding="utf-8")
    if stale:
        raise SystemExit("Missing or stale pages: " + ", ".join(stale))


if __name__ == "__main__":
    main()

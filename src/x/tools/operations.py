# /// script
# requires-python = ">=3.12"
# ///
"""Updates the query ids and feature flags in `src/x/operations.blood` from X's public web app.

    uv run src/x/tools/operations.py

It reads the signing page and its main script without cookies. Run it when X refuses the query id of a
request, then run `blood test`.
"""

import json
import re
import urllib.request
from pathlib import Path

TABLE = Path(__file__).parents[1] / "operations.blood"
PAGE = "https://x.com/i/jf/"
STATE = "window.__INITIAL_STATE__="
BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0"


def get(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": BROWSER, "Accept": "*/*"})
    with urllib.request.urlopen(request, timeout=30) as reply:
        return reply.read().decode("utf-8")


def found(pattern: str, text: str, what: str) -> re.Match[str]:
    match = re.search(pattern, text, re.DOTALL)
    if match is None:
        raise SystemExit(f"{what} was not found. X may have changed its site.")
    return match


def main() -> None:
    page = get(PAGE)
    script = get(found(r"https://abs\.twimg\.com/responsive-web/client-web/main\.\w+\.js", page, "The main script")[0])
    start = found(re.escape(STATE), page, "The page's state").end()
    flags = json.JSONDecoder().raw_decode(page[start:])[0]["featureSwitch"]["defaultConfig"]
    table = TABLE.read_text("utf-8")
    for name in ("UserByScreenName", "Likes"):
        operation = found(
            rf'queryId:"([\w-]+)",operationName:"{name}",.{{0,80}}?featureSwitches:\[([^\]]*)\]', script, name
        )
        names = re.findall(r'"(\w+)"', operation[2])
        # A flag without a value counts as off.
        lines = "".join(f'            ("{n}", {str(flags.get(n, {}).get("value") is True).lower()})\n' for n in names)
        old = found(rf'name: "{name}"\n.*?\n        field_toggles', table, f"{name} in {TABLE.name}")[0]
        new = f'name: "{name}"\n        query_id: "{operation[1]}"\n        features: [\n{lines}        ]\n        field_toggles'
        table = table.replace(old, new)
        print(f"{name}: {operation[1]}, {len(names)} flags")
    TABLE.write_text(table, "utf-8", newline="\n")


if __name__ == "__main__":
    main()

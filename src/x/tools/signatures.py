# /// script
# requires-python = ">=3.12"
# dependencies = ["gallery-dl==1.32.17", "XClientTransaction==1.0.3"]
# ///
"""Writes `src/x/signature_cases_tests.blood`: made-up signing inputs and the signatures they must give.

    uv run src/x/tools/signatures.py

Two programs compute every signature, and the script stops if they differ. gallery-dl's signer is itself
adapted from XClientTransaction, so a match shows that `sign.blood` is a faithful rewrite. It does not
show that X still accepts the algorithm. gallery-dl is GPL-2.0-only, so it only runs here as a black box.
"""

import base64
import random
import re
import time
from pathlib import Path
from types import SimpleNamespace

import bs4
from gallery_dl.extractor.utils.twitter_transaction_id import ClientTransaction as GalleryDl
from x_client_transaction import ClientTransaction as XClientTransaction

ROOT = Path(__file__).parents[3]
ANIMATIONS = re.findall(r'"(M [^"]+)"', (ROOT / "src/sim/animations.blood").read_text("utf-8"))
SCRIPT = "https://abs.twimg.com/responsive-web/client-web/ondemand.s.c0ffee1a.js"
PATH = "/i/api/graphql/ck5KkZ8t5cOmoLssopN99Q/UserByScreenName"
# The byte that `std.sys.Random.Fixed` gives first. Both programs draw their own, so theirs is replaced.
RANDOM_BYTE = 0xE2
EPOCH = 1682924400


def home_page(key: str) -> str:
    frames = "".join(
        f'<svg viewBox="0 0 24 24" id="loading-x-anim-{i}"><g><path d="M1 2z"></path><path d="{d}"></path></g></svg>'
        for i, d in enumerate(ANIMATIONS)
    )
    return (
        f'<html><head><meta name="twitter-site-verification" content="{key}"/></head><body>{frames}'
        '<script>e=>e+"."+({7:"shared",20113:"ondemand.s"}[e]||e)+"."+{7:"beef01",20113:"c0ffee1"}[e]+"a.js"'
        "</script></body></html>"
    )


def script(indices: list[int]) -> str:
    return "let a=" + "+".join(f"(k[{i}], 16)" for i in indices)


def with_random_byte(signature: str | bytes) -> str:
    text = signature if isinstance(signature, str) else signature.decode()
    raw = base64.b64decode(text + "=" * (-len(text) % 4))
    plain = [b ^ raw[0] for b in raw[1:]]
    return base64.b64encode(bytes([RANDOM_BYTE, *(b ^ RANDOM_BYTE for b in plain)])).decode().rstrip("=")


def by_gallery_dl(key: str, indices: list[int]) -> str:
    asked = []

    def request(url, **_):
        asked.append(url)
        return SimpleNamespace(text=script(indices), content=script(indices).encode(), status_code=200)

    log = SimpleNamespace(**dict.fromkeys(("debug", "info", "warning", "error"), lambda *_: None))
    signer = GalleryDl()
    extractor = SimpleNamespace(request=request, log=log, cache=lambda call, *args, **_: call(*args))
    signer.initialize(extractor, home_page(key))
    assert asked == [SCRIPT], asked
    return with_random_byte(signer.generate_transaction_id("GET", PATH))


def by_x_client_transaction(key: str, indices: list[int]) -> str:
    signer = XClientTransaction(bs4.BeautifulSoup(home_page(key), "html.parser"), script(indices))
    return with_random_byte(signer.generate_transaction_id("GET", PATH))


def main() -> None:
    draw = random.Random(2026)
    cases = []
    for _ in range(40):
        key = base64.b64encode(draw.randbytes(48)).decode()
        indices = [draw.randrange(48) for _ in range(draw.choice([3, 4, 4, 4]))]
        now = draw.randrange(1_700_000_000, 1_800_000_000)
        time.time = lambda now=now: float(now)
        expected = by_gallery_dl(key, indices)
        assert expected == by_x_client_transaction(key, indices), (key, indices, now)
        cases.append((key, indices, now, expected))
    rows = "\n".join(
        f'    SignatureCase {{ key: "{k}", indices: {i}, now: {n}, expected: "{e}" }}' for k, i, n, e in cases
    )
    (ROOT / "src/x/signature_cases_tests.blood").write_text(
        "namespace utils.x\n\n"
        "/// Signatures of `GET " + PATH + "`.\n"
        "/// Written by `src/x/tools/signatures.py`. Do not edit.\n"
        "priv fn signature_cases() -> Vec<SignatureCase> { [\n" + rows + "\n] }\n",
        encoding="utf-8",
        newline="\n",
    )


main()

"""Fetch a vendor's landing page and the few pages the method needs.

The method asks for: the landing page, the main product or platform page,
the AI page if there is one, and one proof page (case study, customer story).
This module finds those on the same domain and returns their text.

Plain HTTP fetching misses pages that render their content with JavaScript.
Pass use_browser=True (needs Playwright) to render pages in headless Chromium.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)

# Link patterns for each page role, most specific first.
ROLE_PATTERNS = {
    "ai": [r"artificial-intelligence", r"/ai(/|$|-)", r"agent", r"copilot", r"autonomous"],
    "platform": [r"/platform", r"/product", r"how-it-works"],
    "proof": [r"case-stud", r"customer", r"success-stor"],
}

# Below this many characters, a page was probably rendered by JavaScript.
THIN_PAGE_CHARS = 1500
MAX_CHARS_PER_PAGE = 30000


@dataclass
class Page:
    role: str
    url: str
    text: str
    method: str  # "fetched" or "rendered"
    thin: bool = False


def _clean_text(html: str) -> tuple[str, BeautifulSoup]:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript", "svg", "iframe"]):
        tag.decompose()
    lines = []
    for el in soup.find_all(["h1", "h2", "h3", "h4", "h5", "p", "li", "td", "th", "blockquote", "figcaption"]):
        text = " ".join(el.get_text(" ", strip=True).split())
        if not text:
            continue
        if el.name in ("h1", "h2", "h3", "h4", "h5"):
            lines.append("\n" + "#" * int(el.name[1]) + " " + text)
        else:
            lines.append(text)
    # Drop exact repeats (carousels and menus often repeat text).
    seen, unique = set(), []
    for line in lines:
        if line not in seen:
            seen.add(line)
            unique.append(line)
    return "\n".join(unique).strip(), soup


def _fetch_http(url: str) -> str:
    with httpx.Client(follow_redirects=True, timeout=30, headers={"User-Agent": USER_AGENT}) as client:
        resp = client.get(url)
        resp.raise_for_status()
        return resp.text


def _fetch_browser(url: str) -> str:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:  # pragma: no cover
        raise SystemExit(
            "Browser mode needs Playwright: pip install playwright && playwright install chromium"
        ) from exc
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(user_agent=USER_AGENT)
        page.goto(url, wait_until="networkidle", timeout=60000)
        # Scroll to trigger lazy-loaded sections.
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1500)
        html = page.content()
        browser.close()
        return html


def fetch_page(url: str, role: str, use_browser: bool = False) -> tuple[Page, BeautifulSoup]:
    html = _fetch_browser(url) if use_browser else _fetch_http(url)
    text, soup = _clean_text(html)
    page = Page(
        role=role,
        url=url,
        text=text[:MAX_CHARS_PER_PAGE],
        method="rendered" if use_browser else "fetched",
        thin=len(text) < THIN_PAGE_CHARS,
    )
    return page, soup


def _same_site(base: str, link: str) -> bool:
    a, b = urlparse(base).netloc.lower(), urlparse(link).netloc.lower()
    return a.removeprefix("www.") == b.removeprefix("www.")


def find_role_links(base_url: str, soup: BeautifulSoup) -> dict[str, str]:
    """Pick one same-site link for each page role, if the landing page links to one."""
    links = []
    for a in soup.find_all("a", href=True):
        href = urljoin(base_url, a["href"]).split("#")[0].rstrip("/")
        if href and _same_site(base_url, href) and href != base_url.rstrip("/"):
            links.append(href)
    found: dict[str, str] = {}
    for role, patterns in ROLE_PATTERNS.items():
        for pattern in patterns:
            match = next(
                (l for l in links if re.search(pattern, urlparse(l).path.lower()) and l not in found.values()),
                None,
            )
            if match:
                found[role] = match
                break
    return found


def normalize_url(url: str) -> str:
    if not re.match(r"^https?://", url):
        url = "https://" + url
    return url.rstrip("/")


def gather(url: str, use_browser: bool = False, extra_urls: list[str] | None = None) -> list[Page]:
    """Return the landing page plus the AI, platform and proof pages it links to."""
    url = normalize_url(url)
    landing, soup = fetch_page(url, "landing", use_browser)
    pages = [landing]
    targets = find_role_links(url, soup)
    for extra in extra_urls or []:
        targets[f"extra:{extra}"] = normalize_url(extra)
    for role, link in targets.items():
        try:
            page, _ = fetch_page(link, role.split(":")[0], use_browser)
            pages.append(page)
        except Exception as exc:  # keep going; the report lists what wasn't read
            pages.append(Page(role=role, url=link, text=f"[Could not load: {exc}]", method="failed", thin=True))
    return pages

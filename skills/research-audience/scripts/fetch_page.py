#!/usr/bin/env python3
"""
Free-first web fetcher, sitemap/link discoverer, and local cache manager.
Inputs: one or more URLs, --cache dir, optional --max-age-hours and --discover.
Outputs: clean markdown files in cache dir, optional urls.json, and per-URL status lines.
"""

import argparse
import concurrent.futures
import datetime
import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)

SKIP_TAGS = {"script", "style", "noscript", "svg", "iframe", "template", "canvas"}
CHROME_TAGS = {"nav", "footer", "aside"}
BLOCK_TAGS = {"p", "div", "section", "article", "main", "li", "tr", "br", "blockquote", "dt", "dd"}
HEADING_TAGS = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### "}

CORE_PATH_PATTERNS = (
    "pricing", "price", "plans", "about", "our-story", "program", "services", "service",
    "products", "product", "solutions", "features", "how-it-works", "testimonials",
    "reviews", "case-stud", "customers", "clients", "faq", "press", "contact",
)
CONTENT_HUB_PATTERNS = ("blog", "resources")

JS_SHELL_MARKERS = (
    "enable javascript",
    "please enable js",
    "javascript is required",
    "just a moment...",
    "checking your browser",
    "verify you are human",
    "cf-browser-verification",
)


class CleanHTMLParser(HTMLParser):
    def __init__(self, base_url: str):
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.base_host = urllib.parse.urlparse(base_url).netloc.lower()
        self.skip_depth = 0
        self.chrome_depth = 0
        self.in_title = False
        self.title_parts = []
        self.chunks = []
        self.all_chunks = []
        self.internal_links = set()

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attr_map = dict(attrs)

        if tag == "a" and "href" in attr_map:
            raw_href = (attr_map["href"] or "").strip()
            if raw_href and not raw_href.startswith(("#", "mailto:", "tel:", "javascript:")):
                full = urllib.parse.urljoin(self.base_url, raw_href)
                parsed = urllib.parse.urlparse(full)
                if parsed.scheme in ("http", "https") and parsed.netloc.lower() == self.base_host:
                    clean_url = urllib.parse.urlunparse(
                        (parsed.scheme, parsed.netloc, parsed.path.rstrip("/") or "/", "", "", "")
                    )
                    self.internal_links.add(clean_url)

        if tag in SKIP_TAGS:
            self.skip_depth += 1
            return
        if tag in CHROME_TAGS:
            self.chrome_depth += 1
        if tag == "title":
            self.in_title = True

        if self.skip_depth > 0:
            return

        prefix = ""
        if tag in HEADING_TAGS:
            prefix = "\n\n" + HEADING_TAGS[tag]
        elif tag == "li":
            prefix = "\n- "
        elif tag in BLOCK_TAGS:
            prefix = "\n"

        if prefix:
            self.all_chunks.append(prefix)
            if self.chrome_depth == 0:
                self.chunks.append(prefix)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in SKIP_TAGS and self.skip_depth > 0:
            self.skip_depth -= 1
            return
        if tag in CHROME_TAGS and self.chrome_depth > 0:
            self.chrome_depth -= 1
        if tag == "title":
            self.in_title = False
        if self.skip_depth == 0 and tag in HEADING_TAGS:
            self.all_chunks.append("\n")
            if self.chrome_depth == 0:
                self.chunks.append("\n")

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        if self.in_title:
            self.title_parts.append(data)
            return
        text = re.sub(r"[ \t\r\f\v]+", " ", data)
        if not text.strip():
            return
        self.all_chunks.append(text)
        if self.chrome_depth == 0:
            self.chunks.append(text)

    def get_markdown(self) -> tuple[str, str]:
        title = html.unescape("".join(self.title_parts)).strip()
        primary = self._normalize("".join(self.chunks))
        if len(primary.split()) < 120:
            fallback = self._normalize("".join(self.all_chunks))
            if len(fallback.split()) > len(primary.split()):
                primary = fallback
        return title, primary

    @staticmethod
    def _normalize(text: str) -> str:
        lines = [line.strip() for line in text.splitlines()]
        cleaned = []
        blank_run = 0
        for line in lines:
            if not line:
                blank_run += 1
                if blank_run <= 1:
                    cleaned.append("")
            else:
                blank_run = 0
                cleaned.append(line)
        return "\n".join(cleaned).strip()


def url_to_filename(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    host = re.sub(r"^www\.", "", parsed.netloc.lower())
    host = re.sub(r"[^a-z0-9]+", "-", host).strip("-")
    path = parsed.path.strip("/")
    path_slug = re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-") if path else "home"
    if len(path_slug) > 60:
        path_slug = path_slug[:60].rstrip("-")
    return f"{host}-{path_slug}.md"


def http_get(url: str, timeout: int = 12) -> tuple[int, str, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", 200)
            ctype = resp.headers.get("Content-Type", "")
            raw = resp.read(2_500_000)
            charset = "utf-8"
            match = re.search(r"charset=([\w-]+)", ctype, re.I)
            if match:
                charset = match.group(1)
            body = raw.decode(charset, errors="replace")
            return status, resp.geturl(), body
    except urllib.error.HTTPError as exc:
        return exc.code, url, ""
    except Exception as exc:
        return 0, url, str(exc)


def fetch_sitemap_urls(base_url: str, timeout: int = 8) -> list[str]:
    parsed = urllib.parse.urlparse(base_url)
    sitemap_url = f"{parsed.scheme}://{parsed.netloc}/sitemap.xml"
    status, _, body = http_get(sitemap_url, timeout=timeout)
    if status != 200 or "<" not in body:
        return []
    urls = []
    try:
        root = ET.fromstring(body)
        for elem in root.iter():
            if elem.tag.endswith("loc") and elem.text:
                loc = elem.text.strip()
                if loc.startswith(("http://", "https://")) and not loc.endswith(".xml"):
                    urls.append(loc)
                    if len(urls) >= 200:
                        break
    except ET.ParseError:
        return []
    return urls


def prioritize_urls(urls: set[str]) -> dict:
    sorted_all = sorted(urls)
    tier_home = []
    tier_core = []
    tier_hubs = []
    tier_articles = []

    for u in sorted_all:
        path = urllib.parse.urlparse(u).path.lower().rstrip("/")
        segments = [s for s in path.split("/") if s]
        is_content_path = bool(segments and segments[0] in CONTENT_HUB_PATTERNS)

        if not segments:
            tier_home.append(u)
        elif not is_content_path and any(p in path for p in CORE_PATH_PATTERNS):
            tier_core.append((len(segments), u))
        elif is_content_path and len(segments) == 1:
            tier_hubs.append(u)
        elif is_content_path:
            tier_articles.append(u)

    tier_core_urls = [u for _, u in sorted(tier_core)]
    key_pages = (tier_home + tier_core_urls + tier_hubs + tier_articles)[:40]

    return {
        "updated": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "total_discovered": len(sorted_all),
        "key_pages": key_pages,
        "all_urls": sorted_all[:200],
    }


def is_cache_fresh(path: pathlib.Path, max_age_hours: float) -> bool:
    if not path.exists() or max_age_hours <= 0:
        return False
    age_seconds = time.time() - path.stat().st_mtime
    return age_seconds <= (max_age_hours * 3600.0)


def process_url(
    url: str,
    cache_dir: pathlib.Path,
    max_age_hours: float,
    min_words: int,
    timeout: int,
    discover: bool,
) -> dict:
    out_path = cache_dir / url_to_filename(url)

    if is_cache_fresh(out_path, max_age_hours):
        text = out_path.read_text(encoding="utf-8", errors="replace")
        words = len(text.split())
        return {
            "url": url,
            "status": "CACHED",
            "path": str(out_path),
            "words": words,
            "links": set(),
        }

    code, final_url, body = http_get(url, timeout=timeout)
    if code in (404, 410):
        return {
            "url": url,
            "status": "NOT_FOUND",
            "path": str(out_path),
            "words": 0,
            "reason": f"http_{code}",
            "links": set(),
        }
    if code == 0:
        err_lower = body.lower()
        is_dns = any(
            m in err_lower
            for m in (
                "nodename nor servname",
                "name or service not known",
                "getaddrinfo failed",
                "temporary failure in name resolution",
            )
        )
        return {
            "url": url,
            "status": "DNS_ERROR" if is_dns else "ESCALATE_FIRECRAWL",
            "path": str(out_path),
            "words": 0,
            "reason": f"network_error: {body[:80]}",
            "links": set(),
        }
    if code in (401, 403, 429, 503) or code >= 400:
        return {
            "url": url,
            "status": "ESCALATE_FIRECRAWL",
            "path": str(out_path),
            "words": 0,
            "reason": f"http_{code}",
            "links": set(),
        }

    parser = CleanHTMLParser(final_url)
    parser.feed(body)
    title, markdown = parser.get_markdown()
    words = len(markdown.split())
    lower_md = markdown.lower()

    if any(marker in lower_md for marker in JS_SHELL_MARKERS):
        return {
            "url": url,
            "status": "ESCALATE_FIRECRAWL",
            "path": str(out_path),
            "words": words,
            "reason": "js_or_bot_wall",
            "links": parser.internal_links if discover else set(),
        }

    if words < min_words:
        return {
            "url": url,
            "status": "ESCALATE_FIRECRAWL",
            "path": str(out_path),
            "words": words,
            "reason": f"thin_content_{words}_words",
            "links": parser.internal_links if discover else set(),
        }

    fetched_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    header = (
        f"---\n"
        f"source: {final_url}\n"
        f"fetched: {fetched_at}\n"
        f"title: {title or 'untitled'}\n"
        f"words: {words}\n"
        f"method: http_fetch\n"
        f"---\n\n"
    )
    out_path.write_text(header + markdown + "\n", encoding="utf-8")
    return {
        "url": url,
        "status": "OK",
        "path": str(out_path),
        "words": words,
        "links": parser.internal_links if discover else set(),
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Free-first parallel HTTP fetcher with local cache and Firecrawl escalation signal."
    )
    ap.add_argument("urls", nargs="+", help="One or more http(s) URLs to fetch")
    ap.add_argument("--cache", required=True, help="Cache directory (e.g. _cache/<slug>)")
    ap.add_argument(
        "--max-age-hours",
        type=float,
        default=168.0,
        help="Reuse cached file if younger than N hours (default: 168 = 7 days; 0 = refresh)",
    )
    ap.add_argument(
        "--min-words",
        type=int,
        default=250,
        help="Minimum word count before signaling ESCALATE_FIRECRAWL (default: 250)",
    )
    ap.add_argument("--timeout", type=int, default=12, help="HTTP timeout in seconds (default: 12)")
    ap.add_argument(
        "--discover",
        action="store_true",
        help="Also discover internal links and /sitemap.xml URLs into <cache>/urls.json",
    )
    args = ap.parse_args()

    cache_dir = pathlib.Path(args.cache)
    cache_dir.mkdir(parents=True, exist_ok=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(6, len(args.urls))) as pool:
        futures = [
            pool.submit(
                process_url,
                u,
                cache_dir,
                args.max_age_hours,
                args.min_words,
                args.timeout,
                args.discover,
            )
            for u in args.urls
        ]
        for fut in futures:
            results.append(fut.result())

    discovered_links = set()
    ok_count = 0
    for r in results:
        discovered_links.update(r.get("links", set()))
        if r["status"] in ("OK", "CACHED"):
            ok_count += 1
            print(f"{r['status']} {r['url']} -> {r['path']} ({r['words']} words)")
        else:
            print(
                f"{r['status']} {r['url']} -> {r['path']} "
                f"(reason: {r.get('reason', 'unknown')})"
            )

    if args.discover and args.urls:
        sitemap_urls = fetch_sitemap_urls(args.urls[0], timeout=min(args.timeout, 8))
        discovered_links.update(sitemap_urls)
        urls_file = cache_dir / "urls.json"
        if urls_file.exists():
            try:
                existing = json.loads(urls_file.read_text(encoding="utf-8"))
                discovered_links.update(existing.get("all_urls", []))
            except Exception:
                pass
        payload = prioritize_urls(discovered_links)
        urls_file.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(
            f"URLS {urls_file} ({payload['total_discovered']} discovered, "
            f"{len(payload['key_pages'])} key pages)"
        )

    return 0 if ok_count > 0 else 2


if __name__ == "__main__":
    sys.exit(main())

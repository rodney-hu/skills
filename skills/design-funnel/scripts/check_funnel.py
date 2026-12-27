#!/usr/bin/env python3
"""Check a funnel page (.html or .jsx) against references/design-rules.md.

  check_funnel.py page.html --type optin          working draft
  check_funnel.py page.html --type optin --final  ready to share: no placeholders, no mock text except `// MOCK ok`
  check_funnel.py page.html --type sales --verbatim  user said "word for word": long parts only warn
  check_funnel.py page.jsx --type challenge --template  allows {{SLOTS}}
  check_funnel.py --selftest

Exit 0: no errors. Exit 1: errors. Exit 2: could not read the page.
Not covered here, check in a browser: layout, sideways scroll, movement, looks.
"""
import argparse
import re
import sys
from pathlib import Path

# type: (most words, most sections)
PAGE = {
    "optin": (120, 3), "waitlist": (120, 3),
    "thankyou": (80, 2), "confirmed": (80, 2), "result": (80, 2), "calendar": (80, 2), "replay": (80, 2), "checkout": (80, 2),
    "bridge": (200, 4), "webinar": (200, 4), "quiz": (200, 4), "application": (200, 4),
    "demo": (200, 4), "episode": (200, 4),
    "offer": (350, 6), "challenge": (350, 6), "sales": (1200, 13),
}
WORDS = {
    "headline": 10, "subhead": 20, "title": 10, "teaser": 20, "result": 20, "body": 40, "bio": 40,
    "a": 40, "quote": 40, "cta": 5, "button": 5, "microcopy": 20, "reassurance": 20, "bullets": 10, "steps": 20,
    "yes": 10, "no": 10, "question": 10, "emailHeadline": 10, "options": 10, "items": 10, "promise": 20,
    "takeaway": 20, "note": 20,
}
CUSTOM_MAX = 60
NOT_COUNTED = {"footer", "custom", "meta"}
SMALL_PAGES = {"thankYou", "confirmed", "calendar", "checkout", "result"}
NO_BUTTON = {"thankyou", "confirmed", "calendar"}
HIDDEN_KEYS = {"error", "href", "embed", "image", "placeholder", "alt", "ariaLabel", "type", "kind", "id", "key", "slug"}
CTA_SLOTS = [("hero", "cta"), ("capture", "button"), ("finalCta", "button"), ("pricing", "cta"), ("nav", "cta"), ("video", "cta"), ("application", "button")]
MARK = re.compile(r"\{\{[^}]*\}\}|\{IMAGE:[^}]*\}|\[[A-Z][A-Z0-9_]*(?::[^\]]*)?\]")


def page_type(name):
    """data-page or pages.<name> to a type: "thank-you" is thankyou, "episode-2" is episode."""
    return re.sub(r"[^a-z]", "", name.lower())


class Literal:
    """Reads a plain JS object literal: strings, numbers, arrays, objects."""

    def __init__(self, src, pos):
        self.s, self.i = src, pos

    def ws(self):
        while True:
            m = re.compile(r"\s+|//[^\n]*|/\*.*?\*/", re.S).match(self.s, self.i)
            if not m:
                return
            self.i = m.end()

    def value(self):
        self.ws()
        c = self.s[self.i]
        if c in "\"'`":
            return self.string()
        if c == "[":
            return self.items("]", self.value)
        if c == "{":
            return dict(self.items("}", self.pair))
        m = re.compile(r"-?[\w.]+").match(self.s, self.i)
        if not m:
            raise ValueError(f"CONTENT must be plain text and lists; stuck at: {self.s[self.i:self.i+30]!r}")
        self.i = m.end()
        return m.group()

    def string(self):
        q, out = self.s[self.i], []
        self.i += 1
        while self.s[self.i] != q:
            if self.s[self.i] == "\\":
                self.i += 1
                out.append({"n": "\n", "t": "\t"}.get(self.s[self.i], self.s[self.i]))
            else:
                out.append(self.s[self.i])
            self.i += 1
        self.i += 1
        return "".join(out)

    def items(self, end, read):
        self.i += 1
        out = []
        while True:
            self.ws()
            if self.s[self.i] == end:
                self.i += 1
                return out
            out.append(read())
            self.ws()
            if self.s[self.i] == ",":
                self.i += 1

    def pair(self):
        if self.s[self.i] in "\"'":
            key = self.string()
        else:
            m = re.compile(r"[\w$]+").match(self.s, self.i)
            if not m:
                raise ValueError(f"bad key in CONTENT at: {self.s[self.i:self.i+30]!r}")
            key, self.i = m.group(), m.end()
        self.ws()
        if self.s[self.i] != ":":
            raise ValueError(f"CONTENT key '{key}' has no value")
        self.i += 1
        return key, self.value()


def leaves(node, path=()):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from leaves(v, path + (k,))
    elif isinstance(node, list):
        for n, v in enumerate(node):
            yield from leaves(v, path + (n,))
    else:
        yield path, node


def count(text):
    return len(re.findall(r"\S*\w\S*", MARK.sub(" X ", text)))


def parse_color(val):
    s = val.strip()
    if re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", s):
        h = s[1:]
        h = "".join(c * 2 for c in h) if len(h) == 3 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgba?\(\s*(\d+)\s*[,\s]\s*(\d+)\s*[,\s]\s*(\d+)(?:\s*[,/]\s*[\d.%]+)?\s*\)|(\d+)\s+(\d+)\s+(\d+)", s)
    if m:
        nums = [int(x) for x in m.groups() if x is not None]
        if all(0 <= n <= 255 for n in nums):
            return tuple(nums)
    return None


def luminance(color):
    ch = [c / 255 for c in parse_color(color)]
    ch = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in ch]
    return .2126 * ch[0] + .7152 * ch[1] + .0722 * ch[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def check(src, kind="optin", jsx=False, final=False, template=False, verbatim=False):
    errors, warns = [], []
    err, warn = errors.append, warns.append
    long = warn if verbatim else err

    m = re.search(r"const\s+CONTENT\s*=\s*", src)
    if not m:
        return ["content: no `const CONTENT = {...}` block"], warns
    reader = Literal(src, m.end())
    try:
        content = reader.value()
    except (ValueError, IndexError) as e:
        return [f"content: cannot read CONTENT ({e})"], warns
    block = src[m.start():reader.i]
    code = src[:m.start()] + src[reader.i:]
    bare = re.sub(r"<!--.*?-->|/\*.*?\*/", "", code, flags=re.S)

    # words
    page_words = 0
    custom = {}
    other_words, result_words = {}, {}
    for path, text in leaves(content):
        key = next((k for k in reversed(path) if isinstance(k, str)), "")
        if key in HIDDEN_KEYS:
            continue
        n, name = count(text), ".".join(map(str, path))
        where = path[2:] if path[0] == "pages" else path
        if where[0] == "custom":
            custom[path[:-len(where)]] = custom.get(path[:-len(where)], 0) + n
        elif key in WORDS and n > WORDS[key]:
            long(f"words: {name} has {n}, most is {WORDS[key]}")
        if path[0] == "pages":
            if path[2] not in NOT_COUNTED:
                other_words[path[1]] = other_words.get(path[1], 0) + n
        elif path[:2] == ("result", "items"):  # the visitor sees one result
            result_words[path[2]] = result_words.get(path[2], 0) + n
        elif path[0] in SMALL_PAGES and page_type(path[0]) != kind:
            other_words[path[0]] = other_words.get(path[0], 0) + n
        elif path[0] not in NOT_COUNTED:
            page_words += n
    most_words, most_sections = PAGE[kind]
    if page_words > most_words:
        long(f"words: page has {page_words}, most for {kind} is {most_words}")
    if result_words:
        other_words["result"] = other_words.get("result", 0) + max(result_words.values())
    for name, n in other_words.items():
        if page_type(name) not in PAGE:
            err(f"pages: '{name}' is not a page type. Use one of: {', '.join(sorted(PAGE))}")
        elif n > PAGE[page_type(name)][0]:
            long(f"words: {name} view has {n}, most is {PAGE[page_type(name)][0]}")
    for n in custom.values():
        if n > CUSTOM_MAX:
            err(f"words: custom part has {n}, most is {CUSTOM_MAX}")

    # sections, counted for each data-page view
    pages = re.findall(r"<\w+[^<>]*\sdata-page=", bare)
    starts = [m.start() for m in re.finditer(r"<\w+[^<>]*\sdata-page=", bare)] if len(pages) > 1 else [0]
    counts = [len(re.findall(r"<section\b", bare[a:b])) for a, b in zip(starts, starts[1:] + [len(bare)])]
    names = re.findall(r"<\w+[^<>]*\sdata-page=[\"']([^\"']+)", bare) if len(pages) > 1 else []
    for i, n in enumerate(counts):  # a view with an unknown name gets the main type
        view = page_type(names[i]) if len(names) == len(counts) else kind
        view = view if view in PAGE else kind
        if n > PAGE[view][1]:
            long(f"sections: page has {n}, most for {view} is {PAGE[view][1]}")
    h1 = len(re.findall(r"<h1\b", bare))
    if h1 != max(1, len(pages)):
        err(f"h1: found {h1}, expected {max(1, len(pages))} (one per page)")

    # tokens and contrast
    root = re.search(r":root\s*\{(.*?)\}", bare, re.S)
    tokens = dict(re.findall(r"--([\w-]+)\s*:\s*([^;}]+)", root.group(1))) if root else {}
    if not root:
        err("tokens: no :root block")
    defined = set(re.findall(r"--([\w-]+)[\"']?\s*[:,]", bare)) | set(re.findall(r"setProperty\(\s*[\"'`]--([\w-]+)", bare))
    for name in sorted({n for n, rest in re.findall(r"var\(\s*--([\w-]+)\s*([,)])", bare) if rest == ")"} - defined):
        err(f"tokens: --{name} is used but never set")
    pairs = [("text", "bg"), ("muted", "bg"), ("text", "surface"), ("muted", "surface"), ("accent-fg", "accent")]
    if re.search(r"(?<![\w-])color\s*:\s*var\(--accent\)|text-\[var\(--accent\)\]", bare):
        pairs.append(("accent", "bg"))
    for fg, bg in pairs:
        a, b = (tokens.get(k, "").strip() for k in (fg, bg))
        if not (parse_color(a) and parse_color(b)):
            if root:
                warn(f"contrast: --{fg} on --{bg} not checked (missing, or unsupported color format)")
        elif contrast(a, b) < 4.5:
            err(f"contrast: --{fg} on --{bg} is {contrast(a, b):.2f}, needs 4.5")
    css_src = "\n".join(re.findall(r"<style\b[^>]*>(.*?)</style>", bare, re.S | re.I))
    transient_sel = re.compile(r":disabled|\[disabled\]|\[aria-busy|\.is-running|\.loading|^\s*(?:\d+%|from|to)\s*$", re.I)
    for sel, body in re.findall(r"([^{};]+)\{([^{}]*)\}", css_src):
        for om in re.finditer(r"(?<![\w-])opacity\s*:\s*([0-9]*\.?[0-9]+)", body):
            val = float(om.group(1))
            if 0 < val < 1:
                if ":placeholder" in sel:
                    err(f"contrast: ::placeholder has opacity {om.group(1)}; set opacity: 1 with --muted so placeholder text stays >= 4.5:1")
                elif not transient_sel.search(sel):
                    warn(f"contrast: opacity {om.group(1)} can drop text below 4.5:1; use --muted or solid colors for readable states")
        if re.search(r"\b(?:badge|pill|chip|tag)\b", sel, re.I) and not re.search(r"button|cta|btn|input", sel, re.I):
            if re.search(r"border-radius\s*:\s*(?:9999?px|50%|var\(--radius\))", body, re.I) and re.search(r"border\s*:|background(?:-color)?\s*:", body, re.I):
                err(f"look: pill badge in selector '{sel.strip()}' (design-rules.md bans pill badges)")
    body_w, non_btn_w, all_w = False, set(), set()
    wmap = {"normal": 400, "bold": 700}
    for sel, body in re.findall(r"([^{};]+)\{([^{}]*)\}", css_src):
        for wm in re.finditer(r"font-weight\s*:\s*(normal|bold|[1-9]00)\b", body, re.I):
            w = wmap.get(wm.group(1).lower()) or int(wm.group(1))
            all_w.add(w)
            if re.search(r"\bbody\b", sel, re.I):
                body_w = True
            if not re.search(r"button|cta|btn", sel, re.I):
                non_btn_w.add(w)
    if non_btn_w and not body_w:
        non_btn_w.add(400)
        all_w.add(400)
    if len(non_btn_w) > 2 or len(all_w) > 3:
        err(f"type: too many font weights (non-button {sorted(non_btn_w)}, all {sorted(all_w)}); max 2 plus 1 for buttons")
    for size in re.findall(r"font(?:-size)?\s*:[^;}]*?\b(\d+(?:\.\d+)?)px", bare):
        if float(size) < 14:
            err(f"type: {size}px text, smallest is 14px")

    # marks
    if "[NEED:" in src:
        err("marks: [NEED: ...] is still in the page")
    if "{{" in block and not template:
        err("marks: {{SLOT}} is still in CONTENT")
    if final:
        links = " ".join(re.findall(r"(?:href|src|action)=[\"']([^\"']*)", bare))
        left = sorted(set(re.findall(r"\[[A-Z][A-Z0-9_ ]+\]|\{IMAGE:[^}]*\}", block + links)))
        if left:
            err("marks: placeholders left: " + ", ".join(left))
        if re.search(r"MOCK(?! ok\b)", block):
            err("marks: // MOCK text left that no one approved")
        if "cdn.tailwindcss.com" in src or "@tailwindcss/browser" in src:
            err("build: Tailwind Play CDN is for mockups only")

    # one CTA
    for group in [content, *(content.get("pages") or {}).values()]:
        labels = {group[g][k] for g, k in CTA_SLOTS if isinstance(group.get(g), dict) and group[g].get(k)}
        if len(labels) > 1:
            (warn if len(pages) > 1 or verbatim else err)("cta: different button words: " + " / ".join(sorted(labels)))
    tags = re.findall(r"<(?:a|button)\b(?:[^>{]|\{(?:[^{}]|\{[^{}]*\})*\})*>", bare)
    tags = [t for t in tags if 'data-cta="primary"' in t]
    if not tags and kind not in NO_BUTTON:
        err('cta: no element has data-cta="primary"')
    targets = {t for tag in tags for t in re.findall(r"href=[\"{]([^\"}]+)", tag)}
    if len(targets) > 1 and len(pages) < 2:
        err("cta: main buttons go to different places: " + ", ".join(sorted(targets)))

    # labels
    fors = {a or b for a, b in re.findall(r"(?:\bfor|htmlFor)=(?:\"([^\"]+)\"|\{([^}]+)\})", bare)}
    for tag in re.findall(r"<(?:input|select|textarea)\b(?:[^>{]|\{(?:[^{}]|\{[^{}]*\})*\})*", bare):
        if re.search(r"type=\"(?:hidden|submit)\"", tag):
            continue
        ident = re.search(r"\bid=(?:\"([^\"]+)\"|\{([^}]+)\})", tag)
        if not ident or (ident.group(1) or ident.group(2)) not in fors:
            err(f"labels: field has no visible label: {' '.join(tag.split())[:60]}")

    # movement
    moves = re.search(r"\btransition\s*:|\banimation\s*:|@keyframes|data-reveal|\btransition-", bare)
    if moves and "prefers-reduced-motion" not in bare:
        err("motion: no prefers-reduced-motion rule")
    if not re.search(r"data-reveal|@keyframes|IntersectionObserver", bare):
        err("motion: nothing moves (motion.md)")
    if re.search(r"(?:^|[},;])\s*\[data-reveal\]\s*\{[^}]*opacity\s*:\s*0", bare):
        err("motion: text is hidden before the script runs; scope it under .motion")

    # words outside CONTENT
    if jsx:
        stray = re.findall(r">\s*([A-Za-z][^<>{}=;()]*?)\s*</", bare)
    else:
        body = re.sub(r"<(script|style|title|noscript|svg)\b.*?</\1>|<!doctype[^>]*>", "", bare, flags=re.S | re.I)
        stray = [t.strip() for t in re.findall(r">([^<]+)<", body) if re.search(r"[A-Za-z]{2}", t)]
        for need, why in (("<title", "<title>"), ("lang=", "lang"), ('name="viewport"', "viewport tag")):
            if need not in src:
                err(f"build: no {why}")
    if stray:
        err("content: words outside CONTENT: " + " | ".join(stray[:4]))

    # generic look
    if re.search(r"background-clip\s*:\s*text|bg-clip-text", bare):
        err("look: gradient text")
    odd = set(re.findall("[\u2700-\u27bf\u2600-\u26ff\U0001F300-\U0001FAFF]", src))
    if odd:
        err("look: decoration marks or emoji: " + " ".join(sorted(odd)))
    caps = len(re.findall(r"text-transform\s*:\s*uppercase|\buppercase\b(?!\s*[;}])", bare))
    if caps > 1:
        warn(f"look: {caps} uppercase styles; no caps label above every heading")
    return errors, warns


GOOD = """<!doctype html><html lang="en"><head><title>x</title><meta name="viewport" content="width=device-width">
<style>:root{--bg:#ffffff;--surface:#f4f4f4;--text:#111111;--muted:#555555;--accent:#1f4fd8;--accent-fg:#ffffff}
body{color:var(--text)} .motion [data-reveal]{opacity:0;transition:opacity .7s}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}</style></head><body>
<section><h1 data-reveal data-t="hero.headline"></h1><label for="e"></label><input id="e" type="email">
<button data-cta="primary"></button></section>
<script>const CONTENT = {
  hero: { headline: 'Sleep through the night', subhead: "Don't count sheep." }, // note
  capture: { button: 'Send Day 1', error: 'Try again' },
  finalCta: { headline: 'Tonight', button: 'Send Day 1' },
};</script></body></html>"""


def selftest():
    long = " ".join(["word"] * 11)
    cases = [  # (find, replace, expected start of error)
        ("Sleep through the night", long, "words: hero.headline"),
        ("Try again'", "Try again' }, extra: { filler: '" + "word " * 130 + "'", "words: page has"),
        ("Try again'", "Try again' }, custom: { mail: '" + "word " * 70 + "'", "words: custom part"),
        ("--muted:#555555", "--muted:#aaaaaa", "contrast: --muted on --bg"),
        ("--accent:#1f4fd8", "--accent:#6366f1", "contrast: --accent-fg on --accent"),
        ("color:var(--text)", "color:var(--text-muted)", "tokens: --text-muted"),
        ("Sleep through the night", "{{HEADLINE}}", "marks: {{SLOT}}"),
        ("Sleep through the night", "[NEED: result]", "marks: [NEED"),
        ("'Tonight', button: 'Send Day 1'", "'Tonight', button: 'Book a call'", "cta: different"),
        ('<label for="e"></label>', "", "labels: field"),
        ("prefers-reduced-motion", "min-width", "motion: no prefers"),
        (".motion [data-reveal]", "[data-reveal]", "motion: text is hidden"),
        ("</h1>", "Hello there</h1>", "content: words outside"),
        ("body{", "small{font-size:12px} body{", "type: 12px"),
        ("</section>", "</section><section></section><section></section><section></section>", "sections: page has 4"),
        ("Tonight", "\u2726 Tonight", "look: decoration"),
        ('data-cta="primary"', "", "cta: no element"),
    ]
    bad = []
    errors, _ = check(GOOD, final=True)
    if errors:
        bad.append(f"good page flagged: {errors}")
    for old, new, want in cases:
        assert old in GOOD, old
        errors, _ = check(GOOD.replace(old, new))
        if not any(e.startswith(want) for e in errors):
            bad.append(f"missed '{want}', got {errors}")
    errors, _ = check(GOOD.replace("Tonight", "[PRICE] tonight"), final=True)
    if not any("placeholders left" in e for e in errors):
        bad.append("missed placeholder in --final")
    if check(GOOD.replace("Tonight", "[PRICE] tonight"))[0]:
        bad.append("placeholder flagged in a draft")
    if check(GOOD.replace("</script>", "document.querySelector('[data-page=thanks]');</script>"))[0]:
        bad.append("a selector in the script was counted as a page")
    long_line = GOOD.replace("'Tonight'", "'" + "one more word " * 5 + "'")
    if not any(e.startswith("words: ") for e in check(long_line)[0]):
        bad.append("missed a long headline")
    errors, warns = check(long_line, verbatim=True)
    if errors or not any(w.startswith("words: ") for w in warns):
        bad.append(f"--verbatim should warn, not fail: {errors}")
    if not any("no one approved" in e for e in check(GOOD.replace("'Tonight',", "'Tonight', // MOCK\n"), final=True)[0]):
        bad.append("missed // MOCK in --final")
    if check(GOOD.replace("'Tonight',", "'Tonight', // MOCK ok\n"), final=True)[0]:
        bad.append("// MOCK ok flagged in --final")
    crowded = GOOD.replace("  finalCta: {", "  confirmed: { filler: '" + "word " * 81 + "' },\n  finalCta: {")
    if not any("confirmed view has 81" in e for e in check(crowded)[0]):
        bad.append("missed a crowded confirmed view")
    views = GOOD.replace("<section>", '<main data-page="a"><section>').replace("</section>", "</section>" + "%s" + '</main><main data-page="b"><h1></h1><section></section></main>')
    if any(e.startswith("sections") for e in check(views % ("<section></section>" * 2))[0]):
        bad.append("sections of two views were added together")
    if not any(e.startswith("sections: page has 4") for e in check(views % ("<section></section>" * 3))[0]):
        bad.append("missed 4 sections in a two-view file")
    many = GOOD.replace("</section>", "</section>" + "<section></section>" * 3)
    if check(many, verbatim=True)[0]:
        bad.append("--verbatim still failed on section count")
    def group(name, n):
        return GOOD.replace("  finalCta: {", "  pages: { " + name + ": { hero: { filler: '" + "word " * n + "' } } },\n  finalCta: {")
    if check(group("sales", 900))[0] or not any("bridge view has 201" in e for e in check(group("bridge", 201))[0]):
        bad.append("a later page must be counted against its own limit")
    if not any(e.startswith("pages: ") for e in check(group("extra", 5))[0]):
        bad.append("missed an unknown page name")
    results = GOOD.replace("  finalCta: {", "  result: { items: [{ filler: '" + "word " * 60 + "' }, { filler: '" + "word " * 60 + "' }] },\n  finalCta: {")
    if check(results)[0]:
        bad.append("quiz results were added together")
    two = GOOD.replace("<section>", '<main data-page="optin"><section>').replace("</section>", '</section></main><main data-page="%s"><h1></h1>' + "<section></section>" * 6 + "</main>")
    if check(two % "sales")[0] or not any("most for bridge is 4" in e for e in check(two % "bridge")[0]):
        bad.append("sections of a later page need its own limit")
    if not any("[CTA_LINK]" in e for e in check(GOOD.replace("</section>", '<a href="[CTA_LINK]"></a></section>'), final=True)[0]):
        bad.append("missed a blank link in the markup")
    if any(e.startswith("cta: no") for e in check(GOOD.replace('data-cta="primary"', 'onClick={() => go()} data-cta="primary"'))[0]):
        bad.append("an arrow function hid the main button")
    if not any("[CHECKOUT LINK]" in e for e in check(GOOD.replace("Tonight", "[CHECKOUT LINK]"), final=True)[0]):
        bad.append("missed a mark with a space")
    if not any(e.startswith("words: custom part") for e in check(group("sales", 5).replace("sales: {", "sales: { custom: { a1: '" + "word " * 61 + "' },"))[0]):
        bad.append("missed a long custom part on a later page")
    if any(e.startswith("cta: no") for e in check(GOOD.replace('data-cta="primary"', ""), kind="thankyou")[0]):
        bad.append("a thank-you page needs no button")
    labels = GOOD.replace("'Tonight', button: 'Send Day 1'", "'Tonight', button: 'Join now'")
    if check(labels, verbatim=True)[0]:
        bad.append("--verbatim must keep given button labels")
    split = GOOD.replace("  finalCta: {", "  application: { button: 'Apply' },\n  finalCta: {")
    if not any(e.startswith("cta: different") for e in check(split)[0]):
        bad.append("missed a form button with other words")
    meta = GOOD.replace("  finalCta: {", "  custom: { items: [{ type: '" + "word " * 35 + "', kind: '" + "word " * 35 + "' }] },\n  finalCta: {")
    if check(meta)[0]:
        bad.append("non-visible metadata keys (type/kind) were counted as words")
    ph_op = GOOD.replace("body{color:var(--text)}", "input::placeholder{opacity:0.75} body{color:var(--text)}")
    if not any(e.startswith("contrast: ::placeholder") for e in check(ph_op)[0]):
        bad.append("missed fractional opacity on ::placeholder")
    dim_op, dim_warn = check(GOOD.replace("body{color:var(--text)}", ".dim{opacity:0.48} body{color:var(--text)}"))
    if dim_op or not any(w.startswith("contrast: opacity") for w in dim_warn):
        bad.append(f"fractional opacity should warn, not fail: errors={dim_op}, warns={dim_warn}")
    end_op, end_warn = check(GOOD.replace("body{color:var(--text)}", ".hide{opacity:0} .show{opacity:1} body{color:var(--text)}"))
    if end_op or end_warn:
        bad.append(f"opacity 0/1 should not flag: errors={end_op}, warns={end_warn}")
    rgb_bad, _ = check(GOOD.replace("--muted:#555555", "--muted:170 170 170"))
    if not any(e.startswith("contrast: --muted on --bg") for e in rgb_bad):
        bad.append(f"missed low-contrast space-separated RGB token: {rgb_bad}")
    w_bad, _ = check(GOOD.replace("body{color:var(--text)}", "body{color:var(--text)} label{font-weight:500} h1{font-weight:600}"))
    if not any(e.startswith("type: too many font weights") for e in w_bad):
        bad.append(f"missed 3 non-button font weights: {w_bad}")
    w_ok, _ = check(GOOD.replace("body{color:var(--text)}", "body{color:var(--text)} h1{font-weight:600} button{font-weight:700}"))
    if w_ok:
        bad.append(f"valid 2+1 weights flagged: {w_ok}")
    busy_err, busy_warn = check(GOOD.replace("body{color:var(--text)}", ".btn[aria-busy=\"true\"]{opacity:0.7} .pane.is-running{opacity:0.35} body{color:var(--text)}"))
    if busy_err or busy_warn:
        bad.append(f"transient busy/running opacity flagged: errors={busy_err}, warns={busy_warn}")
    pill_err, _ = check(GOOD.replace("body{color:var(--text)}", ".example-tag{border:1px solid #ccc;border-radius:var(--radius)} body{color:var(--text)}"))
    if not any(e.startswith("look: pill badge") for e in pill_err):
        bad.append(f"missed pill badge selector: {pill_err}")
    print("\n".join(bad) or f"selftest: {len(cases) + 32} passed")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", nargs="?")
    ap.add_argument("--type", choices=sorted(PAGE), default="optin")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--template", action="store_true")
    ap.add_argument("--verbatim", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.page:
        ap.error("give a page, or --selftest")
    try:
        src = Path(args.page).read_text(encoding="utf-8")
    except OSError as e:
        print(f"cannot read page: {e}")
        return 2
    errors, warns = check(src, args.type, args.page.endswith(".jsx"), args.final, args.template, args.verbatim)
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"{'FAIL' if errors else 'PASS'}: {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Deterministic social copy validator for copy-social.

Enforces universal root anti-slop rules, verb-only `leverage` detection,
platform container limits (X 280 chars with emoji = 2, LinkedIn ~140-char
mobile fold, 3000-char LinkedIn cap), link placement, hashtag caps, and
`--voice-override` precedence.

Usage:
  python3 scripts/validate_social.py --mode <hook|x-hook|li-short|li-long|x-short|x-thread|x-reply> [--voice-override] [--json] <file | ->
  python3 scripts/validate_social.py --selftest
"""

import argparse
import json
import re
import sys
from pathlib import Path

MODES = ("hook", "x-hook", "li-short", "li-long", "x-short", "x-thread", "x-reply")

# Noun/adjective context where `leverage` is allowed. Verb uses fail.
LEVERAGE_NOUN_BEFORE = {
    "high", "low", "the", "a", "more", "less", "some", "real", "no", "zero",
    "any", "enough", "own", "my", "your", "our", "their", "his", "her", "its",
    "creating", "create", "creates", "gain", "gaining", "build", "building",
    "get", "have", "has", "of", "with", "use", "using",
}
LEVERAGE_NOUN_AFTER = {
    "in", "of", "is", "was", "over", "for", "and", "to", "on", "at", "comes",
    "point", "points", "ratio",
}

# Universal root anti-slop patterns: (regex, label, case_sensitive)
FORBIDDEN_PATTERNS = [
    (
        r"\b(?:delve|tapestry|testament|landscape|realm|navigate|unlock|unleash|"
        r"elevate|empower|seamless|robust|pivotal|crucial|vital|game-changer|"
        r"cutting-edge|ever-evolving|foster|harness|journey|embark|showcase|"
        r"underscore|intricate|nuanced|holistic|synerg(?:y|ies)|optimiz\w*|"
        r"utiliz\w*|strategic\w*|best-in-class|world-class|thought leadership)\b",
        "banned word",
        False,
    ),
    (
        r"\b(?:truly|really|incredibly|absolutely|genuinely|literally|deeply|"
        r"very|super|extremely)\b",
        "emphasis crutch",
        False,
    ),
    (
        r"\b(?:could potentially|may possibly|it's worth noting|"
        r"it's important to remember|serves as|stands as|boasts)\b",
        "slop phrase",
        False,
    ),
    (
        r"\b(?:let's dive in|here's the thing|the truth is|let's break it down|"
        r"and that changes everything|great question|i hope this helps|"
        r"let me know if|happy to help)\b",
        "staged run-up or chatbot residue",
        False,
    ),
    (
        r"\b(?:it's not [^.,!?\n]{2,45}, it's |not just [^.,!?\n]{2,45}, but |"
        r"this isn't about [^.,!?\n]{2,45}\.|isn't about [^.,!?\n]{2,45}\.\s*it's about )",
        "fake contrast",
        False,
    ),
    (r"(?m)(?:^|[.!?]\s+)(?:full stop|period)\.", "dramatic closer", False),
    (r"\b(?:experts say|studies show)\b", "borrowed authority (name the source)", False),
    (r"(?:--|\s\u2013\s)", "double dash or en dash between clauses", True),
    (r"\u2014", "em dash (use period, comma, colon, or parentheses)", True),
    (r"[\u201c\u201d\u2018\u2019]", "curly quotes (use straight quotes)", True),
]

# Full emoji grapheme clusters so multi-codepoint emoji count as 1 emoji (2 X chars).
_EMOJI_BASE = (
    r"[\U0001F300-\U0001FAFF"
    r"\U00002600-\U000027BF"
    r"\U0001F000-\U0001F02F"
    r"\U0001F0A0-\U0001F0FF]"
)
_EMOJI_MOD = r"[\U0001F3FB-\U0001F3FF]?"
_EMOJI_VS = r"\ufe0f?"
_EMOJI_UNIT = f"{_EMOJI_BASE}{_EMOJI_MOD}{_EMOJI_VS}"
EMOJI_CLUSTER_RE = re.compile(
    rf"(?:[\U0001F1E6-\U0001F1FF]{{2}}|[#*0-9]\ufe0f?\u20e3|{_EMOJI_UNIT}(?:\u200d{_EMOJI_UNIT})*)"
)

URL_RE = re.compile(r"(?:https?://\S+|\bwww\.\S+)", re.IGNORECASE)
HASHTAG_RE = re.compile(r"(?<!\w)#[A-Za-z][A-Za-z0-9_]*")
MENTION_RE = re.compile(r"(?<!\w)@[A-Za-z0-9_.-]+")
UNICODE_STYLED_RE = re.compile(r"[\U0001D400-\U0001D7FF]")
THREAD_MARKER_RE = re.compile(r"^(?:\(?\d+/\d+\)?|\d+/)\s+")
THREAD_LINE_RE = re.compile(r"(?m)^(?:\(?\d+/\d+\)?|\d+/)\s+")
THREAD_RULE_RE = re.compile(r"(?m)^\s*---+\s*$")
NEED_TAG_RE = re.compile(r"\[NEED:[^\]]+\]")

BAD_OPENER_RE = re.compile(
    r"^(?:before:|myth:|a thread:|unpopular opinion:\s*$|"
    r"i'm excited to\b|excited to share\b|let's talk about\b|"
    r"i've been reflecting on\b|i've been thinking a lot about\b)",
    re.IGNORECASE,
)

ENGAGEMENT_BAIT_RE = re.compile(
    r"\b(?:comment yes|like if you agree|rt if you agree|repost if you agree|"
    r"reply yes|tag \d+ (?:people|friends)|link in bio|smash subscribe|"
    r"read more below|as i wrote on linkedin)\b",
    re.IGNORECASE,
)

CANNED_REPLY_RE = re.compile(
    r"^(?:great point|great post|love this|100% agree|totally agree|"
    r"so true|couldn't agree more|this!)\b",
    re.IGNORECASE,
)

WEAK_CLOSER_RE = re.compile(r"(?:what do you think|thoughts|agree)\?\s*$", re.IGNORECASE)


def count_emoji(text: str) -> int:
    return len(EMOJI_CLUSTER_RE.findall(text))


def x_char_count(text: str) -> int:
    emoji_count = count_emoji(text)
    remainder = EMOJI_CLUSTER_RE.sub("", text)
    return len(remainder) + 2 * emoji_count


def count_words(text: str) -> int:
    return len(text.split())


def count_need_tags(text: str) -> int:
    return len(NEED_TAG_RE.findall(text))


def leverage_verb_hits(text: str) -> list[str]:
    """Return each instance of `leverage` used as a verb."""
    hits = []
    for m in re.finditer(r"\b(?:high-|low-)?leverag(?:e|es|ed|ing)\b", text, re.IGNORECASE):
        word = m.group(0).lower()
        if word.startswith(("high-", "low-")):
            continue
        if word != "leverage":
            hits.append(word)
            continue
        before = re.findall(r"[\w']+", text[: m.start()].lower())
        prev = before[-1] if before else ""
        rest = text[m.end() :]
        if prev in LEVERAGE_NOUN_BEFORE or re.match(r"\s*([.,!?;:)]|$)", rest):
            continue
        after = re.findall(r"[\w']+", rest.lower())
        if after and after[0] in LEVERAGE_NOUN_AFTER:
            continue
        hits.append(f"{prev} leverage {after[0] if after else ''}".strip())
    return hits


def find_urls(text: str) -> list[str]:
    return URL_RE.findall(text)


def find_hashtags(text: str) -> list[str]:
    return HASHTAG_RE.findall(text)


def find_mentions(text: str) -> list[str]:
    return MENTION_RE.findall(text)


def has_unicode_bold_italic(text: str) -> bool:
    return bool(UNICODE_STYLED_RE.search(text))


def strip_thread_marker(line: str) -> str:
    return THREAD_MARKER_RE.sub("", line.strip(), count=1).strip()


def is_all_caps_line(line: str) -> bool:
    cleaned = strip_thread_marker(line)
    words = re.findall(r"[A-Za-z]+", cleaned)
    if len(words) < 3:
        return False
    letters = "".join(words)
    upper_count = sum(1 for ch in letters if ch.isupper())
    return upper_count / len(letters) >= 0.8


def check_opener(line1: str) -> list[str]:
    cleaned = strip_thread_marker(line1)
    issues = []
    match = BAD_OPENER_RE.search(cleaned)
    if match:
        issues.append(f"Weak or label-only opener: '{match.group(0).strip()}'")
    if is_all_caps_line(line1):
        issues.append("ALL CAPS opening line")
    return issues


def find_engagement_bait(text: str) -> list[str]:
    return sorted({m.group(0).strip() for m in ENGAGEMENT_BAIT_RE.finditer(text)})


def find_canned_reply_opener(text: str) -> str | None:
    match = CANNED_REPLY_RE.search(text.lstrip())
    return match.group(0).strip() if match else None


def split_paragraphs(text: str) -> list[str]:
    return [block.strip() for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]


def split_thread(text: str) -> list[str]:
    stripped = text.strip()
    if not stripped:
        return []
    if THREAD_RULE_RE.search(stripped):
        parts = THREAD_RULE_RE.split(stripped)
    elif len(THREAD_LINE_RE.findall(stripped)) >= 2:
        parts = re.split(r"(?m)(?=^(?:\(?\d+/\d+\)?|\d+/)\s+)", stripped)
    else:
        parts = split_paragraphs(stripped)
    return [part.strip() for part in parts if part.strip()]


def check_anti_slop(text: str, prefix: str = "") -> list[str]:
    issues = []
    for pattern, label, case_sensitive in FORBIDDEN_PATTERNS:
        flags = 0 if case_sensitive else re.IGNORECASE
        matches = {m.group(0).strip() for m in re.finditer(pattern, text, flags)}
        if matches:
            issues.append(f"{prefix}{label}: {', '.join(sorted(matches))}")
    lev_hits = leverage_verb_hits(text)
    if lev_hits:
        issues.append(f"{prefix}'leverage' as a verb (write 'use'): {', '.join(lev_hits)}")
    return issues


def first_nonempty_line(text: str) -> str:
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return ""


def non_empty_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def check_linkedin_common(
    text: str,
    paragraphs: list[str],
    results: dict[str, list[str]],
    voice_override: bool,
) -> None:
    fold_len = len(paragraphs[0])
    if fold_len <= 140:
        results["passed"].append(f"Opening paragraph fits mobile fold: {fold_len}/140 chars")
    else:
        results["failed"].append(
            f"Opening paragraph exceeds ~140-char mobile fold: {fold_len} chars"
        )

    total_chars = len(text)
    if total_chars <= 3000:
        results["passed"].append(f"Total length: {total_chars}/3000 chars")
    else:
        results["failed"].append(f"Total length exceeds LinkedIn 3000-char limit: {total_chars}")

    urls = find_urls(text)
    if urls:
        results["failed"].append(
            f"External link in LinkedIn body (move to first comment): {', '.join(urls)}"
        )
    else:
        results["passed"].append("No external links in body")

    tags = find_hashtags(text)
    if len(tags) > 3:
        results["failed"].append(f"Too many hashtags: {len(tags)} (max 3 on LinkedIn)")
    else:
        results["passed"].append(f"Hashtags: {len(tags)}/3")

    if has_unicode_bold_italic(text):
        results["failed"].append("Unicode bold/italic characters found (breaks screen readers)")
    else:
        results["passed"].append("No Unicode styled formatting")

    opener_issues = check_opener(first_nonempty_line(text))
    if opener_issues:
        results["failed"].extend(opener_issues)

    bait = find_engagement_bait(text)
    if bait:
        results["failed"].append(f"Engagement bait or off-platform artifact: {', '.join(bait)}")

    if not voice_override:
        emoji_count = count_emoji(text)
        if emoji_count > 2:
            results["warnings"].append(f"Emoji count: {emoji_count} (recommended 0-2 on LinkedIn)")
        if tags and len(paragraphs) > 1:
            earlier = "\n\n".join(paragraphs[:-1])
            if find_hashtags(earlier):
                results["warnings"].append("Hashtag found before the final paragraph")
        for idx, para in enumerate(paragraphs, 1):
            if len(para) > 400:
                results["warnings"].append(f"Paragraph {idx} is {len(para)} chars (split wall of text)")
        if "!!" in text or text.count("!") > 1:
            results["warnings"].append("Multiple or stacked exclamation marks found")


def validate_text(
    content: str,
    mode: str,
    voice_override: bool = False,
) -> dict[str, object]:
    results: dict[str, list[str]] = {"passed": [], "warnings": [], "failed": []}
    text = content.strip()

    if not text:
        results["failed"].append("Empty input")
        return {"mode": mode, "voice_override": voice_override, "need_tags": 0, **results}

    need_tags = count_need_tags(text)
    if need_tags:
        results["passed"].append(f"[NEED: ...] tags flagged: {need_tags}")

    if voice_override:
        results["passed"].append(
            "Voice override active: register length, emoji restraint, rhythm, and closer defaults deferred to active voice skill"
        )

    paragraphs = split_paragraphs(text)

    if mode != "x-thread":
        slop = check_anti_slop(text)
        if slop:
            results["failed"].extend(slop)
        else:
            results["passed"].append("No banned words, slop patterns, or forbidden punctuation")

    if mode in ("hook", "x-hook"):
        if mode == "hook":
            raw_len = len(text)
            if raw_len <= 140:
                results["passed"].append(f"Hook length: {raw_len}/140 chars (LinkedIn mobile fold)")
            else:
                results["failed"].append(
                    f"Hook exceeds LinkedIn ~140-char mobile fold: {raw_len} chars"
                )

        xc = x_char_count(text)
        if xc <= 280:
            results["passed"].append(f"X length: {xc}/280 chars (emoji = 2)")
        else:
            results["failed"].append(f"Hook exceeds X 280-char limit: {xc} chars")

        urls = find_urls(text)
        if urls:
            msg = "External link in hook (none above the fold)" if mode == "hook" else "External link in hook"
            results["failed"].append(f"{msg}: {', '.join(urls)}")
        mentions = find_mentions(text)
        if mentions:
            msg = "@mention in hook (none above the fold)" if mode == "hook" else "@mention in hook"
            results["failed"].append(f"{msg}: {', '.join(mentions)}")
        tags = find_hashtags(text)
        if tags:
            results["failed"].append(f"Hashtag in hook (max 0): {', '.join(tags)}")

        opener_issues = check_opener(first_nonempty_line(text))
        if opener_issues:
            results["failed"].extend(opener_issues)
        if text.count("?") >= 3:
            results["failed"].append(f"Stacked questions in hook: {text.count('?')} (max 2)")
        bait = find_engagement_bait(text)
        if bait:
            results["failed"].append(f"Engagement bait or off-platform artifact: {', '.join(bait)}")

        if not voice_override:
            lines = non_empty_lines(text)
            if len(lines) > 3:
                results["warnings"].append(f"Hook has {len(lines)} lines (target 1-3 lines)")
            if mode == "hook":
                line1_len = len(lines[0]) if lines else 0
                if line1_len > 70:
                    results["warnings"].append(f"Line 1 is {line1_len} chars (target under ~70)")

    elif mode == "li-short":
        check_linkedin_common(text, paragraphs, results, voice_override)
        wc = count_words(text)
        if not voice_override:
            if 40 <= wc <= 150:
                results["passed"].append(f"Word count: {wc} (li-short target 40-150)")
            else:
                results["failed"].append(f"Word count out of range for li-short: {wc} (target 40-150)")

    elif mode == "li-long":
        check_linkedin_common(text, paragraphs, results, voice_override)
        wc = count_words(text)
        if not voice_override:
            if 150 <= wc <= 400:
                results["passed"].append(f"Word count: {wc} (li-long target 150-400)")
            else:
                results["failed"].append(f"Word count out of range for li-long: {wc} (target 150-400)")
            if len(paragraphs) < 2:
                results["warnings"].append("Single paragraph in li-long (use blank lines between beats)")

    elif mode == "x-short":
        xc = x_char_count(text)
        if xc <= 280:
            results["passed"].append(f"X length: {xc}/280 chars (emoji = 2)")
        else:
            results["failed"].append(f"Exceeds X 280-char limit: {xc} chars (emoji = 2)")

        urls = find_urls(text)
        if urls:
            results["failed"].append(f"External link in X body (move to reply): {', '.join(urls)}")
        else:
            results["passed"].append("No external links in body")

        tags = find_hashtags(text)
        if len(tags) > 1:
            results["failed"].append(f"Too many hashtags: {len(tags)} (max 1 on X)")
        else:
            results["passed"].append(f"Hashtags: {len(tags)}/1")

        opener_issues = check_opener(first_nonempty_line(text))
        if opener_issues:
            results["failed"].extend(opener_issues)

        bait = find_engagement_bait(text)
        if bait:
            results["failed"].append(f"Engagement bait or off-platform artifact: {', '.join(bait)}")

        if not voice_override:
            emoji_count = count_emoji(text)
            if emoji_count > 1:
                results["warnings"].append(f"Emoji count: {emoji_count} (recommended 0-1 on X)")
            if WEAK_CLOSER_RE.search(text):
                results["warnings"].append("Weak closer (use a landing line or specific question)")

    elif mode == "x-thread":
        tweets = split_thread(text)
        if len(tweets) < 2:
            results["failed"].append(f"Thread needs at least 2 posts (found {len(tweets)})")
        else:
            results["passed"].append(f"Thread count: {len(tweets)} posts")

        thread_slop_found = False
        for idx, tweet in enumerate(tweets, 1):
            prefix = f"Tweet {idx}: "
            slop = check_anti_slop(tweet, prefix=prefix)
            if slop:
                thread_slop_found = True
                results["failed"].extend(slop)

            xc = x_char_count(tweet)
            if xc > 280:
                results["failed"].append(f"{prefix}exceeds X 280-char limit ({xc} chars, emoji = 2)")

            urls = find_urls(tweet)
            if idx == 1 and urls:
                results["failed"].append(
                    f"{prefix}external link in tweet 1 (move to tweet 2+ or reply): {', '.join(urls)}"
                )
            elif idx > 1 and urls:
                results["passed"].append(f"{prefix}link allowed in tweet 2+")

            tags = find_hashtags(tweet)
            if len(tags) > 1:
                results["failed"].append(f"{prefix}too many hashtags ({len(tags)}, max 1)")

            if idx == 1:
                opener_issues = check_opener(first_nonempty_line(tweet))
                for issue in opener_issues:
                    results["failed"].append(f"{prefix}{issue}")

            bait = find_engagement_bait(tweet)
            if bait:
                results["failed"].append(
                    f"{prefix}engagement bait or off-platform artifact: {', '.join(bait)}"
                )

            if not voice_override:
                emoji_count = count_emoji(tweet)
                if emoji_count > 1:
                    results["warnings"].append(
                        f"{prefix}emoji count {emoji_count} (recommended 0-1 per tweet)"
                    )

        if not thread_slop_found and tweets:
            results["passed"].append("No banned words, slop patterns, or forbidden punctuation")

        if not voice_override and len(tweets) >= 2 and not (5 <= len(tweets) <= 9):
            results["warnings"].append(
                f"Thread has {len(tweets)} posts (standard target 5-9; micro-threads 2-3 allowed)"
            )

    elif mode == "x-reply":
        xc = x_char_count(text)
        if xc <= 280:
            results["passed"].append(f"X length: {xc}/280 chars (emoji = 2)")
        else:
            results["failed"].append(f"Exceeds X 280-char limit: {xc} chars (emoji = 2)")

        urls = find_urls(text)
        if urls:
            results["warnings"].append(
                f"External link in X reply (avoid hard-selling on others' tweets; allowed in self-replies): {', '.join(urls)}"
            )
        else:
            results["passed"].append("No external links in reply")

        tags = find_hashtags(text)
        if len(tags) > 1:
            results["failed"].append(f"Too many hashtags: {len(tags)} (max 1 on X)")
        else:
            results["passed"].append(f"Hashtags: {len(tags)}/1")

        canned = find_canned_reply_opener(text)
        if canned:
            results["failed"].append(f"Canned reply opener: '{canned}'")

        bait = find_engagement_bait(text)
        if bait:
            results["failed"].append(f"Engagement bait or off-platform artifact: {', '.join(bait)}")

        if not voice_override:
            emoji_count = count_emoji(text)
            if emoji_count > 1:
                results["warnings"].append(f"Emoji count: {emoji_count} (recommended 0-1 on X)")
            if WEAK_CLOSER_RE.search(text):
                results["warnings"].append("Weak closer (end on a landing line)")

    return {"mode": mode, "voice_override": voice_override, "need_tags": need_tags, **results}


def print_results(results: dict[str, object]) -> None:
    mode = str(results["mode"]).upper()
    suffix = " [VOICE OVERRIDE]" if results["voice_override"] else ""
    print(f"\nSOCIAL VALIDATION ({mode}){suffix}")
    print("-" * 50)
    if results["passed"]:
        print("PASSED:")
        for item in results["passed"]:
            print(f"  [PASS] {item}")
    if results["warnings"]:
        print("WARNINGS:")
        for item in results["warnings"]:
            print(f"  [WARN] {item}")
    if results["failed"]:
        print("FAILED:")
        for item in results["failed"]:
            print(f"  [FAIL] {item}")
    verdict = "PASS" if not results["failed"] else "FAIL"
    print("-" * 50)
    print(
        f"RESULT: {verdict} ({len(results['failed'])} failed, {len(results['warnings'])} warnings)\n"
    )


def run_selftest() -> int:
    failures = []
    total = 0

    def expect_pass(name: str, text: str, mode: str, voice_override: bool = False) -> None:
        nonlocal total
        total += 1
        res = validate_text(text, mode, voice_override=voice_override)
        if res["failed"]:
            failures.append(f"{name}: expected PASS, got {res['failed']}")

    def expect_fail_contains(
        name: str,
        text: str,
        mode: str,
        needles: list[str],
        voice_override: bool = False,
    ) -> None:
        nonlocal total
        total += 1
        res = validate_text(text, mode, voice_override=voice_override)
        joined = " | ".join(res["failed"]).lower()
        for needle in needles:
            if needle.lower() not in joined:
                failures.append(f"{name}: missing failure '{needle}' in {res['failed']}")

    # 1. Clean hook
    expect_pass(
        "clean_hook",
        "No-shows went from 9 a month to 2.\n\nOne $15 change did it.",
        "hook",
    )

    # 2. Bad hook (> 140 chars, @mention, #tag, warm-up opener, 3 questions)
    bad_hook = (
        "Let's talk about @someone #growth and why this opening hook keeps going "
        "far past the mobile fold? Why wait? Why guess? Why ignore this extra padding right here?"
    )
    expect_fail_contains(
        "bad_hook",
        bad_hook,
        "hook",
        ["140-char mobile fold", "@mention", "hashtag", "weak or label-only opener", "stacked questions"],
    )

    # 3. Clean li-short with noun/adj leverage and 2 hashtags at end
    clean_li_short = (
        "Building leverage starts with one cut.\n\n"
        "We stopped answering the phone during grooming hours. No-shows were costing us 9 appointments a month.\n\n"
        "So we moved bookings online with a $15 deposit. It was a high-leverage change for the team.\n\n"
        "#operations #smallbiz"
    )
    expect_pass("clean_li_short", clean_li_short, "li-short")

    # 4. Bad li-short (fold > 140, link in body, 4 hashtags, Unicode bold, > 150 words)
    long_fold = "A" * 145
    styled_word = "\U0001D401\U0001D428\U0001D425\U0001D41D"
    filler_words = " ".join(["simple"] * 155)
    bad_li_short = (
        f"{long_fold}\n\n"
        f"{styled_word} move: read https://example.com for details.\n\n"
        f"{filler_words}\n\n"
        "#one #two #three #four"
    )
    expect_fail_contains(
        "bad_li_short",
        bad_li_short,
        "li-short",
        ["140-char mobile fold", "external link", "too many hashtags", "unicode bold", "word count out of range"],
    )

    # 5. li-short --voice-override relaxes word count but keeps hard limits + anti-slop
    short_25 = (
        "My week ran smoother after one cut.\n\n"
        "I removed four recurring status meetings and sent a three-bullet note on Friday morning instead."
    )
    expect_pass("li_short_voice_override_passes_short", short_25, "li-short", voice_override=True)
    bad_override = (
        f"{'X' * 145}\n\n"
        "We should leverage https://example.com today.\n\n"
        "#a #b #c #d"
    )
    expect_fail_contains(
        "li_short_voice_override_keeps_hard",
        bad_override,
        "li-short",
        ["140-char mobile fold", "external link", "too many hashtags", "'leverage' as a verb"],
        voice_override=True,
    )

    # 6. li-long normal and --voice-override
    li_long_ok = (
        "I write a week of client updates in 40 minutes.\n\n"
        + " ".join(["Each Friday I sort clients into three buckets and send a two-line note."] * 14)
        + "\n\nWhich step would you steal first?"
    )
    expect_pass("clean_li_long", li_long_ok, "li-long")
    li_long_90 = (
        "Short opening line here.\n\n"
        + " ".join(["Each Friday I send one short note to every client on time."] * 7)
    )
    expect_fail_contains("li_long_too_short", li_long_90, "li-long", ["word count out of range"])
    expect_pass("li_long_voice_override", li_long_90, "li-long", voice_override=True)

    # 7. x-short emoji = 2 math (including ZWJ emoji)
    expect_pass("x_emoji_exact_280", "a" * 276 + "\U0001F525\U0001F680", "x-short")
    expect_fail_contains("x_emoji_281", "a" * 277 + "\U0001F525\U0001F680", "x-short", ["280-char limit"])
    zwj = "\U0001F468\u200d\U0001F4BB"
    expect_pass("x_zwj_exact_280", "a" * 278 + zwj, "x-short")
    expect_fail_contains("x_zwj_281", "a" * 279 + zwj, "x-short", ["280-char limit"])

    # 8. Bad x-short (link, 2 hashtags, engagement bait)
    bad_x = "Read https://example.com and RT if you agree #one #two"
    expect_fail_contains(
        "bad_x_short",
        bad_x,
        "x-short",
        ["external link", "too many hashtags", "engagement bait"],
    )

    # 9. Clean 6-tweet x-thread with blank lines inside tweets and link in tweet 6
    clean_thread = (
        "1/ I spent $4,200 on my first launch and sold 11 copies.\n\n"
        "4 mistakes. The second one cost the most.\n\n"
        "2/ I built for 5 months before telling anyone.\n\n"
        "By launch day I had 40 subscribers.\n\n"
        "3/ I spent $2,600 on cold ads.\n\n"
        "9 of the 11 sales came from friends.\n\n"
        "4/ I priced it at $19.\n\n"
        "Refund requests: 3 out of 11.\n\n"
        "5/ I launched on a Friday night in August.\n\n"
        "Open rate: 18%.\n\n"
        "6/ Next launch: build the list first.\n\n"
        "Full notes: https://example.com/notes"
    )
    expect_pass("clean_x_thread", clean_thread, "x-thread")

    # 10. Bad x-thread (A thread: opener, link in tweet 1, tweet 2 over 280 chars)
    bad_thread = (
        "1/ A thread: read https://example.com\n\n"
        f"2/ {'b' * 280}\n\n"
        "3/ Closing line."
    )
    expect_fail_contains(
        "bad_x_thread",
        bad_thread,
        "x-thread",
        ["tweet 1: external link", "tweet 1: weak or label-only opener", "tweet 2: exceeds x 280-char limit"],
    )

    # 11. Clean and bad x-reply
    expect_pass(
        "clean_x_reply",
        "we use 6-minute deploys now. killed the full rebuild on every push and cached the stable layer.",
        "x-reply",
    )
    expect_fail_contains(
        "bad_x_reply_canned",
        "Great point! " + "x" * 275,
        "x-reply",
        ["canned reply opener", "280-char limit"],
    )

    # 12. Anti-slop and verb-only leverage
    sloppy = (
        "Let's dive in \u2014 we should leverage our seamless platform to optimize results. "
        "It's not about tools, it's about mindset. Really bold. \u201cHello\u201d"
    )
    expect_fail_contains(
        "anti_slop_and_verb_leverage",
        sloppy,
        "x-short",
        [
            "banned word",
            "emphasis crutch",
            "staged run-up",
            "fake contrast",
            "em dash",
            "curly quotes",
            "'leverage' as a verb",
        ],
    )
    expect_pass(
        "noun_and_adj_leverage",
        "Creating leverage comes from repeatable checklists. High-leverage and low-leverage work look different on the calendar.",
        "x-short",
    )

    # 13. x-hook allows >140 chars (no LinkedIn fold) up to 280 chars
    x_hook_170 = "W" * 170
    expect_pass("x_hook_over_140_passes", x_hook_170, "x-hook")
    expect_fail_contains("hook_over_140_fails", x_hook_170, "hook", ["140-char mobile fold"])
    expect_fail_contains("x_hook_over_280_fails", "W" * 281, "x-hook", ["280-char limit"])

    # 14. x-reply external link warns instead of failing
    total += 1
    reply_link_res = validate_text("Full breakdown is here: https://example.com/notes", "x-reply")
    if reply_link_res["failed"]:
        failures.append(f"x_reply_link_warns_not_fails: unexpected failure {reply_link_res['failed']}")
    elif not any("link" in w.lower() for w in reply_link_res["warnings"]):
        failures.append(f"x_reply_link_warns_not_fails: missing link warning in {reply_link_res['warnings']}")

    # 15. New anti-slop patterns (dramatic closers, borrowed authority, clause dashes) and safe cases
    new_slop = (
        "This changes habits. Full stop. Period. "
        "Experts say teams move faster. Studies show one -- two or one \u2013 two."
    )
    expect_fail_contains(
        "anti_slop_new_patterns",
        new_slop,
        "x-short",
        ["dramatic closer", "borrowed authority", "double dash or en dash"],
    )
    expect_pass(
        "anti_slop_new_patterns_no_false_positives",
        "We tested this for a 30-day period. Keep threads to 5\u20139 tweets.",
        "x-short",
    )
    rule_thread = (
        "1/ First tweet with a concrete number: 42%.\n\n---\n\n"
        "2/ Second tweet explains the change.\n\n---\n\n"
        "3/ Third tweet closes."
    )
    expect_pass("rule_separated_x_thread_no_dash_fp", rule_thread, "x-thread")

    if failures:
        print("SELFTEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print(f"SELFTEST PASSED ({total}/{total} assertions)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate social drafts against platform limits, anti-slop rules, and voice override precedence."
    )
    parser.add_argument(
        "--mode",
        choices=MODES,
        default="li-short",
        help="Social format mode to validate.",
    )
    parser.add_argument(
        "--voice-override",
        action="store_true",
        help="Defer register length, emoji, rhythm, and closer defaults to an active voice skill.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print validation result as JSON.",
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="Run built-in unit tests and exit.",
    )
    parser.add_argument("file", nargs="?", help="Path to text file, or '-' for stdin.")
    args = parser.parse_args()

    if args.selftest:
        sys.exit(run_selftest())

    if not args.file:
        parser.print_help()
        sys.exit(1)

    if args.file == "-":
        content = sys.stdin.read()
    else:
        path = Path(args.file)
        if not path.exists():
            print(f"Error: File not found: {path}", file=sys.stderr)
            sys.exit(1)
        content = path.read_text(encoding="utf-8")

    results = validate_text(content, args.mode, voice_override=args.voice_override)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_results(results)
    sys.exit(0 if not results["failed"] else 1)


if __name__ == "__main__":
    main()

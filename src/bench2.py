"""Benchmark module 2. Docstrings are the specification."""

import re
import string
import threading
from decimal import ROUND_HALF_UP, Context, Decimal


def paginate(items, page, per_page):
    """Return the items on a 1-indexed page.

    Page 1 is the first per_page items. A page past the end returns [].
    Raise ValueError if page < 1 or per_page < 1.
    """
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page must be >= 1")
    start = (page - 1) * per_page
    return items[start:start + per_page]


def parse_duration(text):
    """Convert a duration like '1d2h30m15s' to seconds.

    Units: d (86400), h (3600), m (60), s (1). Units may be omitted but must
    appear in that order. Raise ValueError for an empty string or any text
    that is not a valid duration.
    """
    units = (86400, 3600, 60, 1)
    match = re.fullmatch(
        r"(?:([0-9]+)d)?(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?", text
    )
    if not text or match is None:
        raise ValueError("invalid duration: %r" % (text,))
    return sum(int(n) * u for n, u in zip(match.groups(), units) if n)


def dedupe(items):
    """Remove duplicates, keeping the first occurrence and the original order."""
    return list(dict.fromkeys(items))


def truncate(text, max_len):
    """Shorten text so the result is at most max_len characters.

    If text is longer than max_len, cut it and end the result with '...' so
    that the total length is exactly max_len. Raise ValueError if max_len < 3.
    """
    if max_len < 3:
        raise ValueError("max_len must be >= 3")
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def word_count(text):
    """Return a dict of word -> count.

    Words are separated by any whitespace, compared case-insensitively, and
    stripped of leading and trailing punctuation. Empty words are ignored.
    """
    counts = {}
    for word in text.split():
        word = word.lower().strip(string.punctuation)
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


class Counter:
    """A counter that is safe to increment from multiple threads."""

    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self.value += 1
            return self.value


def round_half_up(x):
    """Round to the nearest integer, with halves rounded away from zero.

    round_half_up(2.5) == 3, round_half_up(-2.5) == -3.
    """
    ctx = Context(prec=1000, rounding=ROUND_HALF_UP)
    return int(Decimal(x).quantize(Decimal(1), context=ctx))

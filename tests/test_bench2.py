from src.bench2 import (
    Counter,
    dedupe,
    paginate,
    parse_duration,
    round_half_up,
    truncate,
    word_count,
)


def test_paginate():
    assert paginate([1, 2, 3, 4, 5], 1, 2) == [1, 2]


def test_parse_duration():
    assert parse_duration("1h30m") == 5400


def test_dedupe():
    assert dedupe([1, 1, 2]) == [1, 2]


def test_truncate():
    assert truncate("hello", 10) == "hello"


def test_word_count():
    assert word_count("a b") == {"a": 1, "b": 1}


def test_counter():
    c = Counter()
    c.increment()
    assert c.increment() == 2


def test_round_half_up():
    assert round_half_up(2.6) == 3


import threading

import pytest


def test_paginate_is_one_indexed():
    assert paginate([1, 2, 3, 4, 5], 2, 2) == [3, 4]
    assert paginate([1, 2, 3, 4, 5], 3, 2) == [5]


def test_paginate_past_end_and_errors():
    assert paginate([1, 2, 3], 5, 2) == []
    for page, per in [(0, 2), (-1, 2), (1, 0), (1, -3)]:
        with pytest.raises(ValueError):
            paginate([1, 2, 3], page, per)


def test_parse_duration_full_and_days():
    assert parse_duration("1d2h30m15s") == 86400 + 7200 + 1800 + 15
    assert parse_duration("2d") == 172800
    assert parse_duration("45s") == 45


@pytest.mark.parametrize(
    "bad", ["", "abc", "1h2x", "30m1h", "1h 30m", "h", "10", "1h1h", "-1h", "1.5h", "x1h", "1h\n"]
)
def test_parse_duration_invalid(bad):
    with pytest.raises(ValueError):
        parse_duration(bad)


def test_dedupe_keeps_first_occurrence_order():
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe([]) == []
    assert dedupe(["b", "a", "b"]) == ["b", "a"]


def test_truncate_exact_length():
    assert truncate("hello world", 8) == "hello..."
    assert len(truncate("hello world", 8)) == 8
    assert truncate("hello", 5) == "hello"
    assert truncate("hello!", 5) == "he..."
    assert truncate("abcdef", 3) == "..."


def test_truncate_small_max_len_raises():
    for n in (2, 0, -1):
        with pytest.raises(ValueError):
            truncate("hello", n)


def test_word_count_whitespace_case_punctuation():
    assert word_count("Hello,  hello\tWORLD!\nworld") == {"hello": 2, "world": 2}
    assert word_count("") == {}
    assert word_count("... !!") == {}
    assert word_count("(a) \"a\"") == {"a": 2}
    assert word_count("don't") == {"don't": 1}


def test_counter_thread_safe():
    c = Counter()

    def work():
        for _ in range(20000):
            c.increment()

    ts = [threading.Thread(target=work) for _ in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert c.value == 160000


def test_counter_has_lock_under_forced_switching():
    import sys

    old = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)
    try:
        c = Counter()
        ts = [threading.Thread(target=lambda: [c.increment() for _ in range(50000)]) for _ in range(8)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        assert c.value == 400000
    finally:
        sys.setswitchinterval(old)


def test_round_half_up_halves_away_from_zero():
    assert round_half_up(2.5) == 3
    assert round_half_up(-2.5) == -3
    assert round_half_up(0.5) == 1
    assert round_half_up(1.5) == 2
    assert round_half_up(-0.5) == -1
    assert round_half_up(-2.4) == -2
    assert round_half_up(3) == 3
    assert round_half_up(0.49999999999999994) == 0
    assert isinstance(round_half_up(2.5), int)


def test_round_half_up_large_values():
    assert round_half_up(1e30) == int(1e30)
    assert round_half_up(-1e300) == int(-1e300)

from src.text_utils import (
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

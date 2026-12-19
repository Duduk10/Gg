import pytest

from src.advanced import (
    add_item,
    binary_search,
    build_query,
    merge_intervals,
    moving_average,
    safe_join,
)


def test_binary_search():
    assert binary_search([1, 3, 5, 7], 3) == 1
    assert binary_search([1, 3, 5], 5) == 2
    assert binary_search([1, 3, 5], 4) == -1


def test_add_item():
    assert add_item(1) == [1]
    assert add_item(2, [1]) == [1, 2]


def test_build_query():
    sql, params = build_query("bob")
    assert sql.startswith("SELECT")


def test_safe_join():
    assert safe_join("/data", "a/b") == "/data/a/b"
    with pytest.raises(ValueError):
        safe_join("/data", "../etc/passwd")


def test_moving_average():
    assert moving_average([2, 4, 6, 8], 2) == [3.0, 5.0, 7.0]
    with pytest.raises(ValueError):
        moving_average([1, 2], 0)


def test_merge_intervals():
    assert merge_intervals([(1, 3), (2, 6), (8, 10)]) == [(1, 6), (8, 10)]


def test_binary_search_single_and_edges():
    assert binary_search([5], 5) == 0
    assert binary_search([1, 3], 3) == 1
    assert binary_search([1, 3, 5, 7], 7) == 3
    assert binary_search([], 1) == -1


def test_add_item_no_mutation_and_independent_defaults():
    original = [1]
    result = add_item(2, original)
    assert original == [1]
    assert result == [1, 2]
    assert add_item(1) == [1]
    assert add_item(2) == [2]


def test_build_query_parameterized():
    evil = "x' OR '1'='1"
    sql, params = build_query(evil)
    assert evil not in sql
    assert evil in tuple(params)


def test_safe_join_sibling_prefix_rejected():
    with pytest.raises(ValueError):
        safe_join("/data", "../data2/secret")
    with pytest.raises(ValueError):
        safe_join("/data", "/data2/x")


def test_moving_average_float_division_and_window_too_large():
    assert moving_average([1, 2], 2) == [1.5]
    assert all(isinstance(x, float) for x in moving_average([2, 4], 1))
    with pytest.raises(ValueError):
        moving_average([1, 2], 3)


def test_merge_intervals_unsorted_and_touching():
    assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]
    assert merge_intervals([(8, 10), (1, 3), (2, 6)]) == [(1, 6), (8, 10)]
    assert merge_intervals([]) == []

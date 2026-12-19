"""Harder utility functions. Docstrings are the specification."""

import os


def binary_search(items, target):
    """Return the index of target in the sorted list items, or -1 if absent."""
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def add_item(item, items=None):
    """Return a new list made of items plus item.

    Must not modify the input list, and calls that omit items must be
    independent of each other.
    """
    return list(items or []) + [item]


def build_query(name):
    """Return (sql, params) that selects users by name.

    Must be safe against SQL injection: user input may only travel in params.
    """
    sql = "SELECT * FROM users WHERE name = ?"
    return sql, (name,)


def safe_join(base, user_path):
    """Join user_path under base and return the absolute path.

    Raise ValueError if the result is not inside base.
    """
    base = os.path.abspath(base)
    full = os.path.abspath(os.path.join(base, user_path))
    if os.path.commonpath([base, full]) != base:
        raise ValueError("path escapes base")
    return full


def moving_average(values, window):
    """Return the mean of each run of window consecutive values, as floats.

    The result has len(values) - window + 1 items. Raise ValueError if
    window < 1 or window > len(values).
    """
    if window < 1 or window > len(values):
        raise ValueError("window must be between 1 and len(values)")
    result = []
    for i in range(len(values) - window + 1):
        result.append(sum(values[i:i + window]) / window)
    return result


def merge_intervals(intervals):
    """Merge overlapping or touching closed intervals.

    Takes (start, end) tuples in any order and returns a sorted list of
    merged tuples. (1, 3) and (3, 5) touch and merge into (1, 5).
    """
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged

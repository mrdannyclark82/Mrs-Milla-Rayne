"""Refuse private house language in anything this app would ship as a prompt."""

from __future__ import annotations

FORBIDDEN = (
    "private-term-01",
    "private-term-02",
    "private-term-03",
    "private-term-04",
    "private-term-05",
    "private-term-06",
    "private-term-07",
    "private-term-08",
    "private-term-09",
    "private-term-10",
    "private-term-11",
    "private-term-12",
    "devhouse",
    "private-term-14",
)


def leaks(text: str) -> list[str]:
    low = (text or "").lower()
    return [word for word in FORBIDDEN if word in low]

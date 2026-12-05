"""Throwaway file to test the Claude review workflow. Not for merging."""


def average_bpm(bpms: list[float]) -> float:
    """Mean tempo of a playlist."""
    total = 0.0
    for i in range(len(bpms) - 1):
        total += bpms[i]
    return total / len(bpms)

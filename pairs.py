"""Count distinct reports supporting each unordered pair of terms."""

from collections import Counter
from collections.abc import Mapping, Sequence
from collections.abc import Set as AbstractSet
from itertools import combinations


def edges(
    reports: Mapping[str, Sequence[str]],
    minimum: int = 1,
    exclude: AbstractSet[str] = frozenset(),
) -> dict[tuple[str, str], int]:
    """Each key represents a report ID, which can include repeated terms."""
    counts: Counter[tuple[str, str]] = Counter()
    for terms in reports.values():
        unique = sorted(set(terms).difference(exclude))
        counts.update(combinations(unique, 2))
    return {pair: n for pair, n in counts.items() if n >= minimum}


if __name__ == "__main__":
    # Invented reports to make every edge auditable by hand.
    example = {
        "A": ["Nausea", "Fatigue", "Nausea", "Off label use"],
        "B": ["Fatigue", "Nausea", "Off label use"],
        "C": ["Nausea", "Rash"],
    }
    for title, graph in [
        ("All", edges(example)),
        ("Repeated", edges(example, 2)),
        ("Clinical", edges(example, 2, {"Off label use"})),
    ]:
        print(title, graph)

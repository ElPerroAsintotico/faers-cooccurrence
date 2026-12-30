from pairs import edges


def test_one_vote_per_report() -> None:
    reports = {"a": ["Y", "X", "X", "Admin"], "b": ["X", "Y"], "c": ["X"]}
    assert edges(reports, minimum=2) == {("X", "Y"): 2}
    assert edges(reports, exclude={"Admin"}) == {("X", "Y"): 2}
    assert edges(reports, minimum=3) == {}

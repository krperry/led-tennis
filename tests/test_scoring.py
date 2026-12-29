"""Points, games, sets, tie-breaks and table tennis."""
import random

import pytest

from scoring import Race, Tennis

NAMES = ("You", "computer")


def win(score, side, games=1):
    for _ in range(games):
        for _ in range(4):
            last = score.point(side)
    return last


def test_love_15_30_40_game():
    score = Tennis()
    seen = [score.digits()]
    for side in (0, 1, 0, 0):
        assert score.point(side) == "point"
        seen.append(score.digits())
    assert seen == [("Lo", "Lo"), ("15", "Lo"), ("15", "15"), ("30", "15"),
                    ("40", "15")]
    assert score.words(NAMES) == "40 to 15."
    assert score.point(0) == "game"
    assert score.games == [1, 0] and score.points == [0, 0]
    assert score.server == 1


def test_deuce_and_advantage():
    score = Tennis()
    for side in (0, 0, 0, 1, 1, 1):
        score.point(side)
    assert score.words(NAMES) == "Deuce." and score.digits() == ("dU", "dU")
    score.point(1)
    assert score.words(NAMES) == "Advantage computer."
    assert score.digits() == ("40", "Ad")
    score.point(0)
    assert score.words(NAMES) == "Deuce."
    score.point(0)
    assert score.words(NAMES) == "Your advantage."
    assert score.point(0) == "game"


def test_a_set_without_tiebreak_needs_a_lead_of_two():
    score = Tennis()
    win(score, 0, 5), win(score, 1, 5)
    assert win(score, 0) == "game" and score.winner is None
    assert score.game_digits() == ("Ad", " 5")
    assert win(score, 1) == "game" and score.game_digits() == ("dU", "dU")
    win(score, 0)
    assert win(score, 0) == "match" and score.winner == 0
    assert score.games == [8, 6]


def test_the_tiebreak():
    score = Tennis(3, True)
    win(score, 0, 2), win(score, 1, 3)
    win(score, 0)
    assert score.breaking and score.server == 0
    servers = []
    for i in range(12):
        servers.append(score.server)
        assert score.point(i % 2) == "point"
    assert servers == [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0]
    assert score.point(0) == "point" and score.words(NAMES) == \
        "Tie-break, 7 to 6."
    assert score.point(0) == "match" and score.games == [4, 3]


@pytest.mark.parametrize("target", [7, 11])
def test_a_race_needs_a_lead_of_two(target):
    score, servers = Race(target), []
    for i in range(2 * target):
        servers.append(score.server)
        assert score.point(i % 2) == "point"
    assert servers[:6] == [0, 0, 1, 1, 0, 0]
    assert servers[-2] != servers[-1]            # one each at the end
    score.point(1)
    assert score.point(1) == "match" and score.winner == 1


def test_random_matches_always_end_with_a_fair_winner():
    for seed in range(200):
        dice = random.Random(seed)
        score = dice.choice((Tennis(), Tennis(6, True), Tennis(3, True),
                             Race(7), Race(11)))
        for _ in range(3000):
            if score.point(dice.randrange(2)) == "match":
                break
        side = score.winner
        counts = getattr(score, "games", score.points)
        assert counts[side] > counts[1 - side]

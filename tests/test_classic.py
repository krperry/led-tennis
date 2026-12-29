"""The original: serves, returns, and the machine."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (BLINK, DARK, DEAD, FAR, FLY, LEFT, LIT, MIDDLE, NEAR,
                     RIGHT, SERVE, STEP, TOSS, Court, button)
from players import OVER


def serve(game, late=0.1):
    side = game.score.server
    which = button(game.column)
    assert game.press(side, which)
    game.update(BLINK + DARK + late)
    game.press(side, which)


def coming(column=2, row=11, **how):
    """The ball comes to the near side."""
    game = Court(2, **how)
    game.hitter, game.state, game.aim = FAR, FLY, column
    game.column, game.row, game.start = column, row, (column, 0)
    game.dwell, game.passed, game.swung = 0.27, 0.0, False
    if row == 11:
        game.dwell *= 2.3
    game.plan = None
    game.take_events()
    return game


def test_a_good_serve_goes_to_the_other_half_across():
    aims = set()
    for seed in range(20):
        game = Court(2, seed=seed)
        assert game.column == 4
        serve(game)
        assert game.state == FLY
        aims.add(game.aim)
    assert aims == {1, 2}


@pytest.mark.parametrize("late, why", [(-0.3, "net"), (LIT * 0.9, "long"),
                                       (LIT + 0.1, "missed")])
def test_bad_serves(late, why):
    game = Court(2)
    serve(game, late)
    assert ("fault", why, 1) in game.events and game.state == SERVE
    assert game.score.points == [0, 0]
    game.take_events()
    game.update(0.6)
    serve(game, late)
    assert game.score.points == [0, 1] and game.state == DEAD
    game.update(1.1)
    assert game.column == 2 and game.tries == 0      # from the other side


def test_the_wrong_button_does_not_serve():
    game = Court(2)
    assert not game.press(NEAR, LEFT) and game.state == SERVE
    game.press(FAR, RIGHT)
    assert game.state == SERVE


@pytest.mark.parametrize("column, which", [
    (0, LEFT), (1, LEFT), (2, LEFT), (3, MIDDLE), (4, RIGHT), (5, RIGHT),
    (6, RIGHT)])
def test_each_button_has_its_part_of_the_court(column, which):
    for one in (LEFT, MIDDLE, RIGHT):
        game = coming(column)
        game.update(0.3)
        game.press(NEAR, one)
        assert (game.hitter == NEAR) == (one == which)


def test_early_is_a_net_ball_and_late_is_out():
    results = []
    for share in range(1, 20):
        game = coming()
        game.update(game.dwell * share / 20)
        game.press(NEAR, LEFT)
        results.append("ok" if game.state == FLY else
                       next(e[2] for e in game.events if e[0] == "point"))
    first, last = results.index("ok"), results.index("long")
    assert set(results[:first]) <= {"net"} and last > first + 8
    assert set(results[last:]) == {"long"}


def test_it_is_harder_near_the_net():
    margins = [coming(row=row).margin() for row in range(6, 12)]
    assert margins == sorted(margins, reverse=True)
    assert margins[0] < 0.4                      # but possible
    assert coming(column=0).margin() > coming(column=1).margin()


def test_no_return_before_the_net_and_one_swing_for_each_light():
    game = coming(row=4)
    game.press(NEAR, LEFT)
    assert game.state == FLY and game.hitter == FAR
    game = coming(row=8)
    game.update(0.13)
    game.press(NEAR, RIGHT)
    game.press(NEAR, LEFT)
    assert game.hitter == FAR


def test_a_missed_ball_is_a_point():
    game = coming(row=9)
    game.update(3)
    assert game.score.points[FAR] == 1


def test_doubles_use_the_lanes_and_singles_do_not():
    for doubles in (False, True):
        aims = set()
        for seed in range(60):
            game = coming(3, doubles=doubles, seed=seed)
            game.update(0.3)
            game.press(NEAR, MIDDLE)
            aims.add(game.aim)
        assert aims == ({0, 1, 2, 4, 5, 6} if doubles else {1, 2, 4, 5})
    assert not Court(1, doubles=True).doubles    # only for people


def play(seed, mode, chunk=1, skill=1.0):
    game, dice, plan = Court(1, False, mode, seed), random.Random(seed), None
    while game.state != OVER and game.ticks < 500000:
        for _ in range(4 // chunk):
            game.update(0.01 * chunk)
        for event in game.take_events():
            if event[0] == "to serve" and event[1] == NEAR:
                game.press(NEAR, event[2])
            elif event[0] == "hit it" and event[1] == NEAR:
                plan = game.ticks + 8, button(game.column)
            elif event[0] == "ball" and event[3] and game.hitter == FAR \
                    and dice.random() < skill:
                plan = game.ticks + 20, button(event[1])
        if plan and game.ticks >= plan[0]:
            game.press(NEAR, plan[1])
            plan = None
    return game.score.games, game.ticks


@pytest.mark.parametrize("mode", STEP)
def test_whole_sets(mode):
    for seed in range(2):
        games, ticks = play(seed, mode)
        assert games[0] > games[1] and (games, ticks) == play(seed, mode, 4)
        assert play(seed, mode, 4, 0.5)[0][1] == 6


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def test_serve_and_return_by_ear(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    assert "You serve with Right Arrow." in app.spoken[-1]
    app.key(pygame.K_RIGHT)
    run_for(app, 0.8)
    assert not heard(app, "now")
    while not heard(app, "now"):
        app.update(0.02)
    app.key(pygame.K_RIGHT)
    assert app.game.state == FLY and len(heard(app, "racket")) == 1
    keys = {0: pygame.K_LEFT, 2: pygame.K_DOWN, 4: pygame.K_RIGHT}
    returned = 0
    for _ in range(3000):
        before = len(app.played)
        app.update(0.02)
        for sound in app.played[before:]:
            if sound[1] == "hit_now":
                run_for(app, 0.15)
                hitter = app.game.hitter
                app.key(keys[sound[2]])
                returned += hitter == FAR and app.game.hitter == NEAR
    assert returned > 3


def test_the_middle_button_shows_the_games(app):
    app.start_play("The original game", 3)
    app.game.score.games = [2, 1]
    app.key(pygame.K_DOWN)
    assert "You 2, computer 1 games" in app.spoken[-1]
    assert app.now.showing > 0 and app.game.state == SERVE
    app.draw()


def test_points_are_told_also_when_the_computer_serves(app):
    app.start_play("The original game", 3)
    app.game.score.server = FAR
    app.game.to_serve()
    while app.game.score.points == [0, 0] and app.game.ticks < 9000:
        app.update(0.02)
    run_for(app, 0.6)
    assert "15" in app.spoken[-1] and app.game.moving


def test_two_players(app):
    app.set_option("Players", "2, or 4 in doubles")
    app.start_play("The original game", 3)
    app.key(pygame.K_d)
    assert app.game.state == SERVE
    app.key(pygame.K_RIGHT)
    assert app.game.state == TOSS
    app.game.score.server = FAR
    app.game.to_serve()
    app.key(pygame.K_a)
    assert app.game.state == TOSS and not app.now.RECORD


def test_the_end_is_told_and_kept(app):
    app.start_play("The original game", 3)
    app.game.score.games, app.game.score.points = [5, 2], [3, 0]
    app.game.point(NEAR, "missed")
    run_for(app, 2)
    assert "You win the set, 6 to 2." in app.spoken[-1]
    assert app.records["original"] == 4

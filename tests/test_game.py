"""The games with running."""
import random

import pygame
import pytest
from helpers import make_app, run_for

from game import (CROSS_LEFT, CROSS_RIGHT, DEAD, FAIL, FAR, FLY, LOB, NEAR,
                  POWER, ROWS, RUN, SERVE, STRAIGHT, Rally)
from main import App
from players import OVER
from scoring import Race, Tennis


def coming(lane=2, me=2, **how):
    """The ball is at the near end."""
    game = Rally(Race(7), 2, **how)
    game.state, game.lane = FLY, lane
    game.fly(FAR, lane, STRAIGHT)
    game.lane, game.row, game.at[NEAR] = lane, ROWS - 1, me
    game.take_events()
    return game


def test_running():
    game = coming()
    for _ in range(2):
        assert game.move(NEAR, 1)
    assert not game.move(NEAR, 1) and game.at[NEAR] == 4
    game = Rally(Race(7), 2)
    assert not game.move(NEAR, 1)                # it serves
    assert game.move(FAR, 1)


def test_you_must_stand_in_the_lane():
    game = coming(lane=1, me=2)
    assert not game.hit(NEAR) and ("air", NEAR) in game.events
    game.move(NEAR, -1)
    assert not game.hit(NEAR)                    # the racket is not back
    game.ready[NEAR] = 0
    assert game.hit(NEAR) and game.hitter == NEAR


def test_no_hit_too_early():
    game = coming()
    game.row -= 1
    assert not game.can_hit(NEAR)
    game.passed = game.step * 0.5
    assert game.can_hit(NEAR)
    game.row -= 1
    assert not game.can_hit(NEAR)


@pytest.mark.parametrize("shot, aim", [
    (STRAIGHT, 2), (CROSS_LEFT, 0), (CROSS_RIGHT, 4), (POWER, 2)])
def test_shots(shot, aim):
    game = coming()
    game.hit(NEAR, shot)
    assert game.aim == aim


def test_shots_differ_in_time_and_stay_in_the_court():
    steps = {}
    for shot in (STRAIGHT, POWER, LOB):
        game = coming()
        game.hit(NEAR, shot)
        steps[shot] = game.step
    assert steps[POWER] < steps[STRAIGHT] < steps[LOB]
    for lane in range(5):
        for shot in (CROSS_LEFT, CROSS_RIGHT, LOB):
            game = coming(lane, lane)
            game.hit(NEAR, shot)
            assert 0 <= game.aim < 5


def test_the_computer_runs_no_faster_than_it_may():
    for level in range(3):
        game = Rally(Tennis(), 1, level, "regular", 2)
        game.hit(NEAR)
        before, last = game.at[FAR], -100
        while game.state == FLY and game.hitter == NEAR:
            game.update(0.01)
            if game.at[FAR] != before:
                assert abs(game.at[FAR] - before) == 1
                assert game.ticks - last >= RUN * 100 - 1
                before, last = game.at[FAR], game.ticks


def play(seed, level, chunk=1, kind=None):
    """A player who runs to the lane that the falling tone tells."""
    game = Rally(kind() if kind else Race(7), 1, level, "regular", seed)
    dice, ready = random.Random(seed), 0
    while game.state != OVER and game.ticks < 400000:
        for _ in range(4 // chunk):
            game.update(0.01 * chunk)
        game.take_events()
        assert 0 <= game.lane < 5 and 0 <= game.row < ROWS
        if game.state == SERVE and game.server == NEAR:
            game.hit(NEAR)
        elif game.state == FLY and game.hitter == FAR \
                and game.ticks >= ready:
            ready = game.ticks + 16
            if game.at[NEAR] != game.aim:
                game.move(NEAR, 1 if game.aim > game.at[NEAR] else -1)
            elif game.row == ROWS - 1 and dice.random() < 0.9:
                game.hit(NEAR, dice.choice((STRAIGHT, CROSS_LEFT,
                                            CROSS_RIGHT, LOB, POWER)))
    return game


@pytest.mark.parametrize("kind", [None, lambda: Race(11),
                                  lambda: Tennis(3, True)])
def test_whole_games(kind):
    for seed in range(3):
        one, two = play(seed, 1, 1, kind), play(seed, 1, 4, kind)
        assert one.state == OVER and one.ticks < 400000
        assert (one.ticks, one.score.points, one.longest) == (
            two.ticks, two.score.points, two.longest)


def test_better_computers_miss_less():
    assert FAIL[0] > FAIL[1] > FAIL[2] > 0
    lost = [sum(play(seed, level).score.points[NEAR] - play(
        seed, level).score.points[FAR] for seed in range(8))
        for level in (0, 2)]
    assert lost[0] > lost[1]


def test_the_practice():
    game = Rally(Race(7), practice=3)
    while game.state != OVER:
        game.update(0.02)
        if game.state == FLY:
            game.at[NEAR] = game.aim
            if game.tried and game.row == ROWS - 1:
                game.hit(NEAR)
    assert (game.good, game.tried) == (2, 3)
    assert game.score.points == [0, 0]


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "extended")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    app.key(pygame.K_SPACE)
    run_for(app, 1, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_player_who_only_listens(app):
    app.start_play("Return practice", 5)
    lane = 2
    while app.game.state != OVER:
        before = len(app.played)
        app.update(0.02)
        for sound in app.played[before:]:
            if sound[1] == "aim":
                while lane != sound[2]:
                    step = 1 if sound[2] > lane else -1
                    run_for(app, 0.12)
                    app.key(pygame.K_RIGHT if step > 0 else pygame.K_LEFT)
                    lane += step
            elif sound[1] == "hit_now":
                run_for(app, 0.06)
                app.key(pygame.K_SPACE)
        if app.game.state == SERVE:
            lane = app.game.at[NEAR]
    run_for(app, 2)
    assert app.game.good >= 9
    assert "You returned" in app.spoken[-1]


def test_two_players_have_their_own_keys(app):
    app.set_option("Players", "2, or 4 in doubles")
    app.start_play("Short game", 5)
    app.key(pygame.K_f)
    assert app.game.state == SERVE
    app.key(pygame.K_d)
    assert app.game.at == [3, 3]
    app.key(pygame.K_UP)
    assert app.game.state == FLY and not app.now.RECORD
    app.key(pygame.K_LEFT)
    assert app.game.at == [2, 3]


def test_a_point_is_told(app):
    app.start_play("Table tennis", 5)
    app.game.score.points = [3, 4]
    app.game.point(NEAR)
    run_for(app, 2)
    assert app.game.state != DEAD
    assert any("You win the point. 4 to 4." in s for s in app.spoken)

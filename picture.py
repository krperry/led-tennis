"""Draws LED Tennis: the handheld of 1980, and the court with players."""
import pygame

from classic import BLINK, DARK, FLY, MIDDLE, SERVE, TOSS, LEFT, RIGHT
from device import AMBER, CYAN, GREEN, Device
from game import LANES, ROWS
from panel import BLACK, RED, WHITE, YELLOW
from players import OVER


class Board(Device):
    CASE, TRIM = (24, 74, 60), (240, 230, 190)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, games) -> None:
        self.body(surface, (430, 134, 340, 540), (222, 214, 192), radius=26)
        black = BLACK if self.contrast else (18, 18, 20)
        pygame.draw.rect(surface, black, (478, 206, 244, 396),
                         border_radius=10)
        for y in (144, 610):
            pygame.draw.rect(surface, black, (444, y, 312, 54),
                             border_radius=8)
        near = ((LEFT, pygame.K_LEFT, 0), (MIDDLE, pygame.K_DOWN, 1),
                (RIGHT, pygame.K_RIGHT, 2))
        far = ((LEFT, pygame.K_a, 0), (MIDDLE, pygame.K_x, 1),
               (RIGHT, pygame.K_d, 2))
        for y, keys in ((618, near), (152, far)):
            for which, key, i in keys:
                self.key(surface, (462 + i * 116, y, 46, 38),
                         which[0].upper(), key, (235, 235, 225), BLACK, 20)
        # the court, with the lanes for doubles at both sides
        left, top, wide, high = 530, 222, 26, 30
        ink = WHITE if self.contrast else (190, 190, 180)
        x2, y2 = left + 7 * wide, top + 12 * high
        pygame.draw.rect(surface, ink, (left, top, 7 * wide, 12 * high), 2)
        for x in (left + wide, x2 - wide):
            pygame.draw.line(surface, ink, (x, top), (x, y2), 2)
        middle = left + 7 * wide // 2
        for y in (top + 3 * high, y2 - 3 * high):
            pygame.draw.line(surface, ink, (left + wide, y),
                             (x2 - wide, y), 2)
        pygame.draw.line(surface, ink, (middle, top + 3 * high),
                         (middle, y2 - 3 * high), 1)
        pygame.draw.line(surface, ink, (left - 8, top + 6 * high),
                         (x2 + 8, top + 6 * high), 4)
        # the digits stand sideways, as they did
        a, b = game.score.game_digits() if games else game.score.digits()
        small = pygame.Surface((132, 34))
        small.fill(black)
        self.segments_at(small, (66, 17), f"{a}{b}".upper(), 13, RED)
        surface.blit(pygame.transform.rotate(small, 90), (488, 336))
        for label, y in (("SCORE", 540), ("GAMES", 268)):
            image = self.font(14).render(label, True, ink)
            surface.blit(pygame.transform.rotate(image, 90), (494, y))
        for row in range(12):
            for column in range(7):
                on = game.state != OVER and (row, column) == (
                    game.row, game.column) and self.ball_on(game)
                at = (left + column * wide + wide // 2,
                      top + row * high + high // 2)
                if on:
                    self.light(surface, at, "dot", RED, 8)
                elif not self.contrast:
                    pygame.draw.circle(surface, (52, 16, 18), at, 3)
        for i, (text, side) in enumerate((("NEAR SIDE", 0),
                                          ("FAR SIDE", 1))):
            y = 560 if side == 0 else 180
            if side == game.machine:
                text = "COMPUTER"
            self.text(surface, text, (225, y), 26)
            self.text(surface, f"{game.score.digits()[side].strip()}",
                      (225, y + 36), 34, YELLOW)
            if game.score.server == side:
                self.lamp(surface, (225, y - 32), True, GREEN, 8)

    @staticmethod
    def ball_on(game) -> bool:
        if game.state == TOSS:           # it blinks, goes out, comes back
            if game.passed < BLINK:
                return int(game.passed * 10) % 2 == 0
            return game.passed >= BLINK + DARK
        return game.state in (SERVE, FLY) or game.ticks // 15 % 2 == 0

    # ---- the new games ---------------------------------------------------
    def court(self, surface, game, table) -> None:
        left, top, wide, high = 390, 160, 84, 50
        ground = (20, 50, 110) if table else (24, 96, 60)
        area = (left, top, LANES * wide, ROWS * high)
        pygame.draw.rect(surface, BLACK if self.contrast else ground, area)
        pygame.draw.rect(surface, WHITE, area, 3)
        middle = top + ROWS * high // 2
        pygame.draw.line(surface, WHITE, (left - 14, middle),
                         (left + LANES * wide + 14, middle), 5)
        x = left + LANES * wide // 2
        pygame.draw.line(surface, WHITE, (x, top), (x, top + ROWS * high), 1)

        def at(lane, row):
            return (left + lane * wide + wide // 2,
                    top + row * high + high // 2)
        for side, color in ((0, YELLOW), (1, CYAN)):
            x, y = at(game.at[side], (ROWS - 1) * (1 - side))
            y += 22 if side == 0 else -22
            pygame.draw.rect(surface, self.lit(color),
                             (x - 36, y - 6, 72, 12), border_radius=6)
        if game.state == FLY:
            where = at(game.aim, (ROWS - 1) * game.hitter)
            pygame.draw.circle(surface, WHITE, where, 20, 3)
        if game.state != OVER:
            self.light(surface, at(game.lane, game.row), "dot", RED, 13)
        far = "FAR SIDE" if game.computer is None else "COMPUTER"
        for side, name, y in ((1, far, 200), (0, "NEAR SIDE", 540)):
            self.text(surface, name, (200, y), 26)
            text = f"{game.good}/{game.tried}" if game.practice else \
                game.score.digits()[side].strip()
            if not game.practice or side == 0:
                self.segments_at(surface, (200, y + 44), text, 24, RED)
            if game.server == side:
                self.lamp(surface, (90, y), True, AMBER, 8)
        for i, (key, name) in enumerate((
                (pygame.K_z, "Z  LEFT"), (pygame.K_UP, "UP  STRAIGHT"),
                (pygame.K_c, "C  RIGHT"), (pygame.K_x, "X  POWER"),
                (pygame.K_v, "V  LOB"))):
            self.key(surface, (890, 250 + i * 62, 200, 50), name, key,
                     size=20)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (24, 74, 60), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (170, 90, 684, 844), border_radius=50)
    pygame.draw.rect(big, WHITE, (230, 150, 564, 724), 16)
    pygame.draw.line(big, WHITE, (190, 512), (834, 512), 26)
    pygame.draw.line(big, WHITE, (512, 300), (512, 724), 12)
    pygame.draw.circle(big, RED, (640, 380), 78)
    pygame.draw.circle(big, (120, 20, 24), (545, 610), 50)
    pygame.draw.circle(big, (70, 14, 18), (470, 790), 34)

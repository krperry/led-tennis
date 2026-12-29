# Testing

## Automatic tests

    uv run pytest

- `tests/test_scoring.py`: deuce, sets, tie-breaks and the change of the serve
- `tests/test_classic.py`: serves, returns and whole sets of the original
- `tests/test_game.py`: running, shots and whole games
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Good, early, late and missed serves, and the double fault
- Each button for its part of the court, and the time for a return
- Deuce, advantage, sets with and without tie-break, and table tennis
- That the computer runs no faster than it may, and only knows what can be
  seen
- The same match from small and large steps of time
- A pretended player who only listens and returns nearly all balls

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.

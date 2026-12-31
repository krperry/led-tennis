# LED Tennis

Tennis for blind and sighted players. The original game plays like Entex's
Electronic Tennis of 1980: an upright court with a ball of light, three
buttons for each side, and a full set with deuce and advantage. You can play
it entirely by ear, and both kinds of player play the same game by the same
rules.

In the extended games you also run from lane to lane and choose your shots.
There is table tennis too.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-tennis/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Entex's Electronic Tennis of 1980. You are at the near end,
and the computer or another person at the far end. Each side has three
buttons: left, middle and right.

To serve, press the button of the side where the ball waits: at first Right
Arrow. The ball goes up. When it lights again and beeps, press the same button
once more. Too early goes into the net, and too late is out. You have two
tries.

When the ball comes, press the button for its part of the court: Left Arrow,
Down Arrow for the middle, or Right Arrow. For blind players low ticks mean
left, middle ones the middle, and high ones right.

Ticks are full and round when the ball is in your half. You may hit it at any
light there. It is easiest at your end, where you hear three quick beeps. Near
the net the time is very short, but the other side has less time too. Early is
a net ball and late is out.

Points are love, 15, 30 and 40. At deuce you need a lead of two. Six games
with a lead of two win the set. The serve changes after each game.

Two players sit at one keyboard. The far side has A, X and D. In doubles the
lanes at the sides count too, and four can play: each one takes a button, and
both the middle one. PRO is faster than AM.

| Key | What it does |
|---|---|
| Left Arrow | The left button |
| Down Arrow, Up Arrow, Space or Enter | The middle button |
| Right Arrow | The right button |
| A, X and D | The buttons of the far side, for two players |
| S | The points |
| G | The games |
| W | Where the ball is |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Players:** 1, against the computer; 2, or 4 in doubles. At first 1,
  against the computer. Against the computer, or two at one keyboard.
- **Skill:** AM; PRO. At first AM. In the original: AM, or PRO with a faster
  ball.
- **Court:** singles; doubles. At first singles. In the original, for two or
  four players: singles, or doubles with the lanes at the sides.

### The extended games

- **Short game:** the first with 7 points, and a lead of two
- **Short set:** three games, with a tie-break
- **Full set:** six games, with a tie-break
- **Table tennis:** the first with 11 points, and a lead of two

Options:

- **Players:** 1, against the computer; 2, or 4 in doubles. At first 1,
  against the computer. Against the computer, or two at one keyboard.
- **Computer players:** easy; regular; hard. At first regular. In the new
  games: how often the computer misses, and how well it aims.
- **Ball speed:** slow; regular; fast. At first slow. In the new games.
- **Practice:** Return practice.

## How to play the extended games

In these games you run. There are five lanes. Left and Right Arrow take you
one lane to the side, and Space hits the ball straight. You must stand in the
lane where the ball arrives.

When the other side hits, a falling tone tells you at once the lane where the
ball will arrive: low is left and high is right. The same place is marked in
the picture. Your own steps make a thin beep of the same height, so go until
the two are alike.

Then three quick beeps say that the ball is at your end: hit it. If you hit
the air, your racket needs a moment.

Z hits two lanes to the left, and C two lanes to the right. X is a power shot:
faster, and the computer misses it more often. V is a lob: slow, and it lands
in any lane.

The short game goes to 7 points and table tennis to 11, both with a lead of
two, and the serve changes after every two points. The short set goes to 3
games and the full set to 6, with a tie-break to 7 points.

Two players: the near side runs with Left and Right Arrow, hits straight with
Up Arrow, and away from the other player with Down Arrow. The far side runs
with A and D, and hits with F and R.

| Key | What it does |
|---|---|
| Left and Right Arrow | Run one lane, or A and D alone |
| Space, Enter or Up Arrow | Hit straight, and serve |
| Z and C | Hit to the left and to the right |
| X | A power shot |
| V | A lob |
| Down Arrow | Hit away from the other player |
| F and R | Far side: hit straight, and away |
| S | The points |
| G | The games |
| W | Where you and the ball are |

## Practice

Practice is in Options, when Game type is extended.

- **Return practice:** ten balls to return

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left | The left button. |
| Directional pad or left stick, up and down | The middle button. |
| Directional pad or left stick, right | The right button. |
| A | The middle button. |
| B | The right button. |
| X | The left button. |
| Y | Where the ball is. |
| Left bumper | The games. |
| Right bumper | The points. |
| Second controller | In a game for two, the second controller plays the far side. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Run one lane. |
| Directional pad or left stick, up | Hit straight, and serve. |
| Directional pad or left stick, down | Hit away from the other player. |
| A | Hit straight, and serve. |
| B | Hit to the right. |
| X | Hit to the left. |
| Y | A lob. |
| Left bumper | Where you and the ball are. |
| Right bumper | The points. |
| Left trigger | Hit away from the other player. |
| Right trigger | A power shot. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The games. |
| Second controller | In a game for two, the second controller plays the far side. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Tennis`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDTennisSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `scoring.py`: points, games, sets and tie-breaks
- `classic.py`: the original court, serve and returns
- `game.py`: the games with running
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Tennis is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Entex, and contains no part
of its programs, manuals, recordings or artwork.

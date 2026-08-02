# Robot Game

A small Pygame toy game created for the MOOC.FI "own game" exercise.

## Prerequisites
- Python 3.8 or newer
- pip

## Install
Install the required dependency into your environment:

```bash
python -m pip install -r requirements.txt
```

## Run
Run the game from the `part14-01_own_game` folder:

```bash
python robogame.py
```

## Gameplay
- Move the robot with the left and right arrow keys.
- The game displays falling coins, monsters, and doors.
- When the game ends, a popup appears with two choices:
  - `Start` to restart the game
  - `Quit` to exit the game

## Window
- The game window is currently set to 800x600 pixels for a compact play area.

## Controls
- Left / Right arrow keys to move the robot
- Mouse or touch: tap left / right third of the screen to move

## Assets
The game loads the following image files from the `assets/` folder (or next to `robogame.py` if needed):
- `robot.png`
- `coin.png`
- `monster.png`
- `door.png`

If an image is missing, the game uses a generated placeholder surface so the game can still run.

## Notes
- The game now uses a simple frame clock for smoother updates.
- Speeds for coins, monsters, and doors are tuned to make the game feel more active.

## Packaging
You can install the game in editable mode to run the `robogame` console entry point:

```bash
python -m pip install -e .
robogame
```

Or run the script directly:

```bash
python robogame.py
```

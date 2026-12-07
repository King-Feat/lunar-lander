# Lunar Lander

**Land gently on the pad using your thrusters.**

![Lunar Lander gameplay](demo.gif)

## How it plays

- Your lander starts with gravity pulling it down. Fire the main thruster to slow your fall and the side thrusters to drift onto the landing pad.
- The pad appears in a random spot in the lower half of the screen each round.
- Turn on **wind** for a harder round: it pushes against whichever way you are drifting.

## Controls

| Key | Action |
| --- | --- |
| **Up arrow** | Main thruster (push up) |
| **Left arrow** | Side thruster, drift left |
| **Right arrow** | Side thruster, drift right |
| **W** | Toggle wind on or off |

## Requirements

- **Python 3.10 or newer**
- **pygame-ce** (or classic `pygame` on Python 3.13 and older)

```
py -m pip install pygame-ce
```

## Run it

```
cd lunar-lander
py main.py
```

## What I built

The sprite, scene and UI engine files (`spriteEngine.py`, `sceneEngine.py`, `uiEngine.py`) are the course engine, adapted from Andy Harris's *gameEngine* (2006). I wrote the game in `main.py`: the lander's thrust physics, the randomized landing pad and the wind mechanic.

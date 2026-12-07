# Animal Race Simulation

A race between four animals, written in Python with the `turtle` module.

Each animal runs in its own lane. Its speed depends on the terrain it crosses
and on the food it eats. The first animal to cross the finish line wins.

## Requirements

Python 3.9 or newer, with `tkinter`. No external library is needed.

`tkinter` is included with the python.org installers for Windows and macOS.
On Debian / Ubuntu: `sudo apt install python3-tk`.

## Run

```bash
python main.py
```

## Tests

```bash
python -m unittest discover tests
```

## Rules

| Animal | Favorite terrain | Food |
|---|---|---|
| Monkey | light green | Banana |
| Dog | burlywood | Bone |
| Turtle | light blue | Lettuce |
| Fox | light coral | Chick |

- Speed = terrain speed x food boost.
- Terrain speed: 1.5 on the favorite terrain, 1 on white, 0.5 on another animal's terrain.
- The boost starts at 1 and doubles each time the animal eats its food.

## Project structure

```
main.py                       game loop and winner display
controller/animalRaceGame.py  creates the track, the animals and the food
models/animalClass.py         Animal and its subclasses: Dog, Monkey, TurtleRacer, Fox
models/foodClass.py           Food and its subclasses: Bone, Banana, Lettuce, Chick
models/raceTrackClass.py      RaceTrack: window, lanes and colored areas
models/assets.py              image paths
images/                       sprites
tests/                        unit tests
```

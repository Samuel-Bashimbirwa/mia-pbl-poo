from pathlib import Path

# The images folder is located from this file, so the game works
# whatever the directory it is launched from.
IMAGES_DIR = Path(__file__).resolve().parent.parent / "images"

IMAGE_FILES = [
    "dog.gif", "monkey.gif", "fox.gif",
    "banana.gif", "bone.gif", "lettuce.gif", "chick.gif",
]


def image(filename):
    """Absolute path (with forward slashes, for Tk) of an image of the images folder."""
    return (IMAGES_DIR / filename).as_posix()


def register_images(screen):
    """Register every image as a shape usable by the turtles."""
    for filename in IMAGE_FILES:
        screen.register_shape(image(filename))

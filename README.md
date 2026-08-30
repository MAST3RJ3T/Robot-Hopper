# Robot Hopper

## Endless Platformer (Python / Pygame)

An endless vertical platformer written in Python with Pygame. You play as a robot exploring a new
planet, jumping from platform to platform without falling off the bottom of the screen. Batteries
scattered on the platforms are worth a point each, and missiles start dropping as the score goes up.

The game is one file, `main.py`, with the art and sound loaded from the folders next to it.

By: **Tej Patel**

---

## Screens

| Title page | Rules page |
| --- | --- |
| ![Title page](images/title%20page.png) | ![Rules page](images/rules.png) |

---

## Running It

Requires Python 3.10 and Pygame 2.1.2.

```
pip install pygame
python main.py
```

A `venv/` with Pygame already installed is included in the repository.

---

## Repository Structure

* `main.py` — the whole game.
* `images/` — backgrounds, menu pages, and the battery, missile, and explosion sprites.
* `imagesL/`, `imagesR/` — the 12 animation frames for the robot facing left and right.
* `sounds/` — the six `.mp3` sound effects.

---

## Gameplay

The robot jumps automatically every time it lands on a platform, so the only thing to control is
which way it moves. The screen scrolls up as you climb, and platforms that fall off the bottom are
reused at the top, so the game runs until you die.

* **Score.** Each battery you touch is worth 1 point. The high score is kept between rounds for as
  long as the program is open.
* **Super jump.** A stronger jump you can trigger yourself. You get one back every 15 points, and can
  only hold one at a time.
* **Game over.** Falling to the bottom of the screen, or getting hit by a missile.

Two things make it harder as the score climbs:

| Score | What changes |
| --- | --- |
| 10 | Missiles start dropping, and drop again on every multiple of 10 |
| 15 | Two platforms start sliding left and right (2 px per frame) |
| 30 | Two more platforms start sliding (3 px per frame) |
| 40 | Two more start sliding (4 px per frame), six of the eight in total |
| 45 | Missiles speed up from 5 to 8 px per frame |

### Controls

| Input | Action |
| --- | --- |
| `A` / `D` | Move left / right |
| `Space` | Super jump, if you have one |
| Jump | Automatic — happens whenever you land on a platform |
| `Esc` | Quit the game (goes back to the menu on the rules and controls pages) |
| Mouse | Menu buttons |

---

## How It Works

### Screen flow

Each page is its own function with its own game loop, and pages move on by calling the next one:

```
titlePage  ->  descriptionPage  ->  mainMenu  ->  mainMenuTimer  ->  play  ->  gameOver  ->  mainMenu
                                       |
                                       +->  rulesOrControls
```

The title page waits for `Enter`. The description page runs for 550 frames (about 9 seconds) and
moves on by itself. The main menu has Play, Rules, Controls, and Quit, and Play goes through a 3-2-1
countdown before the game starts. The rules and controls pages share one function, which takes a
string saying which of the two to draw.

### Menu buttons

Every button is a `pygame.Rect`. A click is a `MOUSEBUTTONDOWN` event that lands inside the
rectangle, checked with `collidepoint`. Comparing the mouse position against the rectangle's edges
every frame is what makes a button light up when you hover over it, and a click sound plays with a
300 ms delay so it is audible before the next page is drawn.

### Movement and jumping

The player is tracked as an x and y position with a velocity for each. Gravity (0.65) is added to the
y velocity every frame, and the y velocity is added to the position, so the robot always falls unless
something sets the velocity negative. Landing on a platform sets it to -15, which is why jumping is
automatic. A super jump uses the same value multiplied by 1.3.

`onPlatform` handles landing. It only counts as a landing if the player overlaps the platform *and*
is moving downward, so you can jump up through a platform and land on it on the way back down.

### Platforms

Eight platforms are stored as `[x, y, width, height]` lists. When one drops below the bottom of the
screen it is moved back above the top with a new random colour and a new x position.

The x position is not fully random. It is picked relative to the previous platform: if that one is
close to the right edge the next spawns to the left, if it is close to the left edge the next spawns
to the right, and if it is somewhere in the middle it goes either way. Without this, two platforms
could end up far enough apart that the jump between them is impossible.

### Scrolling

Nothing about the camera moves — the world moves instead. When the player is above the middle of the
screen and still moving up, the platforms and the background are shifted down by the player's y
velocity, which keeps the robot near the middle of the screen while everything scrolls past it.

The background is two copies of the same image stacked on top of each other. Each one is reset back
to the top once it passes the bottom, so the two of them loop forever without a gap.

### Batteries and missiles

Both are `pygame.Rect` objects used as hitboxes, checked against the player with `colliderect`.

Batteries sit on six of the eight platforms and follow whichever platform they belong to, so they
move with the sliding ones. Collecting one plays a sound, adds a point, and moves the battery off the
screen until its platform is recycled.

The three missiles are released together whenever the score hits a multiple of 10, each at a random x
inside its own third of the screen, and they fall until they pass the bottom. Missile collision uses
a small 20x20 rectangle at the centre of the player rather than the full sprite, so clipping the edge
of a missile is not a hit. On a real hit, the explosion image is drawn over the player and the game
waits 1.5 seconds before the game over screen.

### Sprite animation

The robot has 12 frames for each direction, loaded into two lists at the start of the game. Which
frame comes next is stored in two lists, `upPic` and `downPic`: the current frame number is used as
an index to look up the next one. Whether the player is moving up or down picks which list is used,
and both end on a repeated frame so the animation holds there instead of looping.

The description page uses a separate `rotate` function. Rotating an image in Pygame changes its size,
so the function crops the result back to the original rectangle around its centre, which keeps the
image from jumping around while it rocks back and forth.

### Sound

Six sound effects, loaded once at startup with their volumes set individually so the quieter ones
(scoring, jumping) do not get buried under the game over and explosion sounds.

---

## Things I Would Add

* Saving the high score to a file so it survives closing the game.
* A pause menu.
* More enemy types, instead of only missiles falling straight down.
* Splitting `main.py` into separate files, and turning the player and platforms into classes.

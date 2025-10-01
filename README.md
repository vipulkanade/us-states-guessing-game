# U.S. States Guessing Game

An interactive educational game built with Python's Turtle graphics where players test their knowledge of U.S. state geography by guessing and labeling states on a map.

## Features

- **Interactive Gameplay**: Type state names to label them on the map
- **Progress Tracking**: See how many states you've guessed (X/50)
- **Visual Feedback**: Correctly guessed states appear on the map with their names
- **Learning Mode**: Exit anytime to save unguessed states to a CSV file for study

## How It Works

1. A blank U.S. map is displayed using Turtle graphics
2. Players enter state names in a popup dialog box
3. Correct guesses are labeled on the map at their geographic coordinates
4. Progress is tracked in the title (e.g., "15/50 Guess the State")
5. Type "Exit" to quit and generate a study list of missed states

## Requirements

- Python 3.x
- pandas library
- turtle (included with Python)

## Installation

```bash
pip install pandas
```

## Usage

```bash
python main.py
```

## Game Controls

- **Input**: Type a state name (case-insensitive) when prompted
- **Exit**: Type "Exit" to quit and save your learning list
- **Goal**: Label all 50 states correctly

## Files

- `main.py` - Main game logic and Turtle graphics implementation
- `50_states.csv` - Dataset containing state names and x/y coordinates for map positioning
- `blank_states_img.gif` - U.S. map background image
- `states_to_learn.csv` - Auto-generated file containing states you missed (created on exit)

## How to Play

1. Run the program
2. A U.S. map appears with a text input box
3. Guess state names one at a time
4. Watch as each correct state appears on the map
5. Try to get all 50 states!
6. Type "Exit" when done to see which states you need to study

## Learning Feature

When you exit the game, it automatically creates `states_to_learn.csv` containing all the states you didn't guess - perfect for studying and improving your geography knowledge!

# The Last Engineer on Mars

## Project Overview

The Last Engineer on Mars is an interactive, scenario-based survival game developed in Python using Object-Oriented Programming (OOP) and the Tkinter graphical user interface library.

The player assumes the role of the chief systems engineer of Ares Colony on Mars. Following a catastrophic system failure, the player must make critical engineering decisions to restore the colony's systems and ensure its survival.

## Game Features

- Ten interactive engineering scenarios.
- Three selectable difficulty levels.
- Dynamic health, oxygen, and battery power management.
- Score tracking and inventory management.
- Thirty possible scenario choices.
- Four possible mission endings.
- Industrial-style Mars engineering control terminal.
- Color-changing segmented digital gauges.
- Hardware-style status indicator lights.

## Object-Oriented Programming

The game implements four classes:

- **Engineer:** Manages the player's name, health, score, and inventory.
- **Colony:** Manages oxygen levels and battery power.
- **Scenario:** Manages scenario descriptions, choices, outcomes, and statistical effects.
- **RepairScenario:** Inherits from the Scenario class and overrides the makeChoice method to incorporate additional battery consumption based on repair difficulty.

The project demonstrates constructors, objects, methods, inheritance, method overriding, and object interaction.

## Graphical User Interface

The graphical user interface was developed using Tkinter and designed to resemble an industrial engineering control terminal on Mars.

The interface includes a metallic monitor bezel, recessed display, permanent terminal header, status indicator lights, and dynamic digital gauges.

The gauges automatically update following each decision and display system conditions using green, orange, and red indicators.

## Mission Outcomes

| Final Score | Mission Outcome |
|---|---|
| 80 or higher | Outstanding Victory |
| 50–79 | Survival Victory |
| 0–49 | Mission Failure |
| Below 0 | Catastrophic Failure |

## Requirements

- Python 3
- Tkinter

## Running the Game

Run the following command from the project directory:

```bash
python main_OOP.py
```

Enter the engineer's name, select a difficulty level, and begin the mission.

## Unit Testing

Unit testing was implemented using the pytest testing framework to verify the functionality of the original function-based version of the game (`main.py`).

The original program was restructured using a main function and an entry-point condition to allow individual functions to be imported and tested without launching the game.

A separate test file, `test_main.py`, was created to perform ten individual unit tests.

### Test Coverage

| Function Tested | Number of Tests | Result |
|---|---:|---|
| Statistics Display | 4 | PASSED |
| Difficulty Settings | 3 | PASSED |
| Statistics Updates | 3 | PASSED |
| **Total** | **10** | **PASSED** |

### Testing Requirements

- Python 3
- pytest

To install pytest:

```bash
python -m pip install pytest
```

### Running the Unit Tests

Run the following command from the directory containing the test file:

```bash
python -m pytest -v
```

### Test Results

- Total tests: 10
- Passed: 10
- Failed: 0
- Success rate: 100%
- Execution time: 0.03 seconds

All ten unit tests passed successfully, verifying the expected behavior of the tested statistics display, difficulty settings, and statistical calculations.

## Developer

Glenn Truett

University of Advancing Technology

MS539 – Programming Concepts
# ⏱️ Countdown Timer + Stopwatch

A simple desktop Countdown Timer + Stopwatch built with **Python** and **Tkinter** that supports both a **Stopwatch** and a **Countdown Timer**. This project was created as a learning exercise to practice object-oriented programming, GUI development, and application architecture.

---

## Overview

This application provides two timing modes:

* **Stopwatch** – Count elapsed time from zero.
* **Countdown Timer** – Count down from a user-defined number of seconds.

The project was designed with a clear separation between the application's logic and its graphical interface, making the code easier to understand, maintain, and extend.

---

## Features

### Stopwatch

* Start counting from `00:00:00`
* Pause the stopwatch
* Stop the stopwatch
* Reset back to zero

### Countdown Timer

* Set a countdown target in seconds
* Start and pause the countdown
* Reset back to the original target
* Displays a **"Time's Up!"** message when the countdown reaches zero

---

## Technologies Used

* Python 3
* Tkinter (GUI)
* Object-Oriented Programming (OOP)

---

## Project Structure

```text
project/
│
├── main.py              # Application controller
├── timer_engine.py      # Timer logic
├── timer_ui.py          # GUI creation
└── README.md
```

### `timer_engine.py`

Responsible for all timer-related logic.

Responsibilities include:

* Keeping track of elapsed time
* Counting up
* Counting down
* Resetting timer values
* Formatting time as `HH:MM:SS`

---

### `timer_ui.py`

Responsible for creating the graphical interface.

Contains:

* Labels
* Buttons
* Entry fields
* Layout management
* GUI widgets

This class contains no timer logic.

---

### `main.py`

Acts as the controller between the UI and the timer engine.

Responsibilities include:

* Connecting button events
* Managing timer updates
* Handling user input
* Updating the display
* Coordinating the engine and the UI

---

## Application Architecture

The project follows a simple separation of responsibilities.

```text
           User
             │
             ▼
      Main Controller
       /            \
      ▼              ▼
 Timer Engine     Timer UI
```

* **Timer Engine** handles the business logic.
* **Timer UI** creates the graphical interface.
* **Main Controller** connects everything together.

This design makes the project easier to modify and extend compared to placing all code inside a single file.

---

## How to Use

### Stopwatch

1. Launch the application.
2. Click **Stopwatch**.
3. Press **Start**.
4. Use **Pause**, **Reset**, or **Stop** as needed.

---

### Countdown Timer

1. Enter the desired countdown time (in seconds).
2. Click **Countdown Timer**.
3. Press **Start**.
4. The timer will count down to zero.
5. When finished, the application displays a **Time's Up!** message.

---

## Concepts Practiced

This project was built primarily as a learning exercise. It helped reinforce concepts such as:

* Object-Oriented Programming
* Separation of Concerns
* Basic MVC-inspired architecture
* Event-driven programming
* GUI development with Tkinter
* State management
* Time formatting
* Working with multiple Python modules

---

## Current Limitations

Currently, the application:

* Accepts countdown input in seconds only.
* Does not play an alarm when the countdown finishes.
* Does not save timer history or settings.
* Has a minimal user interface focused on functionality rather than appearance.

These limitations are intentional, as the project's primary goal was learning and practicing software design rather than building a production-ready application.

---

## Possible Future Improvements

Some ideas for future development include:

* Support for `HH:MM:SS` input
* Alarm sound on completion
* Dark mode
* Progress bar
* Lap functionality
* Keyboard shortcuts
* Improved input validation
* Custom themes
* Packaging as a standalone executable

---

## Lessons Learned

While developing this project, I practiced:

* Organizing code into multiple modules
* Separating business logic from the user interface
* Designing classes with clear responsibilities
* Managing application state
* Using Tkinter's event loop instead of blocking the GUI
* Building a complete desktop application from scratch

---

<img width="1913" height="1079" alt="Screenshot 2026-06-29 174146" src="https://github.com/user-attachments/assets/0eb1437c-0bde-42bd-85ee-65379d98dd1f" />
<img width="1527" height="1079" alt="Screenshot 2026-06-29 174223" src="https://github.com/user-attachments/assets/386c8add-3b9e-4212-9e6d-ca04db9bbc42" />
<img width="1893" height="1079" alt="Screenshot 2026-06-29 174210" src="https://github.com/user-attachments/assets/52b8c8d8-af6c-4b55-8839-21fd2601b19e" />

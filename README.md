# The Pro Ultimate Matrix Prank

Welcome to the Pro Ultimate Matrix Prank, a harmless but spectacular script designed to simulate a flashy, hacker-style takeover of a computer screen. It's perfect for a bit of fun with friends and colleagues, triggering a dazzling array of terminal animations only when the machine is idle.

![GIF Placeholder: A short animation showing the various prank modes in action would go here.]

## Features

- **Idle-Time Activation**: The prank lies dormant until the user is away, then springs into action.
- **Multi-Terminal Madness**: Opens up to 10 terminal windows at once for maximum effect.
- **Dynamic & Randomized**: Terminals appear at random positions and sizes, run for a random duration, and open/close chaotically.
- **12 Spectacular Animations**: A wide variety of animation modes keeps the prank looking fresh and surprising:
    - **Matrix**: The classic green falling characters.
    - **Glitch**: A chaotic mix of symbols and "SYSTEM GLITCH" banners.
    - **Flash**: Rapidly flashing colors and characters.
    - **Boot**: A simulated boot sequence from a fictional "NEXUS-OS".
    - **Hacker**: A fake hacking sequence showing network scans and payload uploads.
    - **Error**: A stream of scary-looking fake kernel panics and system errors.
    - **Rainstorm**: A digital storm of falling characters.
    - **Fire**: An animation of ASCII flames consuming the terminal.
    - **Typing**: Simulates someone typing code live into the terminal.
    - **Warning**: Blinking, high-priority system warnings.
    - **CPU**: A fake CPU monitor showing bogus high-load progress bars.
    - **Color Cycle**: A smooth, cycling rainbow of text.
- **Sound Effects**: Optional beeps and system sounds add to the drama (platform dependent).
- **Safe & Easy to Stop**: The script creates no permanent files and does not persist. To stop it, simply go to the terminal where it was launched and press `Ctrl+C`.

## Requirements

- Python 3
- **On Linux**: Requires at least one common terminal emulator (e.g., `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`). For the most accurate idle detection, `xprintidle` is recommended (`sudo apt-get install xprintidle` or equivalent).
- **On Windows**: Works out of the box with `cmd.exe` or `powershell.exe`.

## How to Use

1.  Save the script as `matrix_prank.py`.
2.  Open a terminal (or command prompt).
3.  Navigate to the directory where you saved the file.
4.  Run the script:
    ```bash
    python3 matrix_prank.py
    ```
5.  Leave the terminal window open and walk away. The prank will begin automatically after a few seconds of keyboard and mouse inactivity.

## Configuration

You can easily customize the prank's behavior by editing the `Config knobs for Pro version` section at the top of the `matrix_prank.py` script.

- `MAX_TERMINALS`: The maximum number of terminals to open at once.
- `IDLE_THRESHOLD_SECONDS`: How many seconds of inactivity are required to trigger the prank.
- `MIN_RUN_SECONDS` / `MAX_RUN_SECONDS`: The minimum and maximum time each terminal window will stay open.
- `PROB_MODE`: This dictionary controls the probability of each animation mode appearing. The values are weights (e.g., `0.10` is a 10% chance). If the random roll doesn't select any of these, it defaults to the classic `matrix` mode. Feel free to adjust these to make your favorite animations more or less frequent!

## How to Stop the Prank

Simply return to the original terminal where you launched the script and press **`Ctrl+C`**. The main script will immediately shut down and automatically close all the terminal windows it opened.

---

> **Disclaimer:** This script is intended for harmless fun and educational purposes only. Use it responsibly and only on computers where you have explicit permission.

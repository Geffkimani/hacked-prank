#!/usr/bin/env python3
"""
ultimate_matrix_all_features.py

Ultimate harmless prank:
- Random colored Matrix
- Multiple animations (matrix, glitch, flashing, fake boot, fake "hacker" sequence)
- Fake terminal errors
- Sound effects (system bell, winsound on Windows, aplay/paplay on Linux if available)
- Random sizes & positions (Linux geometry, Windows best-effort resizing)
- Idle-only activation
- Opens up to 10 terminals, random open/close behavior, reappears after a pause
- Safe: no persistence, easy to stop with Ctrl+C

Requirements:
- Python 3
- On Linux: terminal emulators (gnome-terminal, xterm, konsole, xfce4-terminal, lxterminal, mate-terminal) — at least one
- On Linux: xprintidle recommended for accurate idle detection (optional)
- On Windows: cmd.exe or powershell.exe (present by default)
"""

import os
import sys
import time
import random
import subprocess
import tempfile
import shutil
import signal

# -----------------------------
# Config knobs for Pro version
# -----------------------------
MAX_TERMINALS = 10
MIN_OPEN = 3
IDLE_THRESHOLD_SECONDS = 8
CYCLE_PAUSE_SECONDS = 3
MIN_RUN_SECONDS = 4
MAX_RUN_SECONDS = 12
SOUND_ENABLED = True
RANDOM_OPEN_CLOSE = True

# Probabilities for modes (sum < 1, remaining will default to matrix)
PROB_MODE = {
    "boot": 0.08,
    "hacker": 0.10,
    "glitch": 0.15,
    "flash": 0.10,
    "error": 0.10,
    "rainstorm": 0.08,
    "fire": 0.08,
    "typing": 0.05,
    "warning": 0.06,
    "cpu": 0.05,
    "colorcycle": 0.05,
}

# -----------------------------
# Idle detection
# -----------------------------
def get_idle_seconds():
    """Return approximate idle seconds on Windows or Linux."""
    try:
        if sys.platform.startswith("win"):
            import ctypes
            class LASTINPUTINFO(ctypes.Structure):
                _fields_ = [("cbSize", ctypes.c_uint),
                            ("dwTime", ctypes.c_ulong)]
            lii = LASTINPUTINFO()
            lii.cbSize = ctypes.sizeof(lii)
            ctypes.windll.user32.GetLastInputInfo(ctypes.byref(lii))
            millis = ctypes.windll.kernel32.GetTickCount() - lii.dwTime
            return millis / 1000.0
        else:
            # Linux: prefer xprintidle if available
            try:
                out = subprocess.check_output(["xprintidle"])
                return int(out.decode().strip()) / 1000.0
            except Exception:
                # fallback: assume idle (avoid requiring xprintidle)
                return 9999.0
    except Exception:
        return 9999.0

# -----------------------------
# Child script template
# -----------------------------
# We'll write a single child script that accepts a mode argument and some geometry/behavior env vars.
CHILD_TEMPLATE = f"""#!/usr/bin/env python3
\"\"\"Pro Ultimate Matrix Prank Child Script.
Modes: matrix, glitch, flash, boot, hacker, error, rainstorm, fire, typing, warning, cpu, colorcycle
\"\"\"

import sys, time, random, shutil, os, subprocess

mode = sys.argv[1] if len(sys.argv) > 1 else "matrix"

try:
    duration = float(os.environ.get("UM_DURATION", "0"))
    if duration <= 0:
        duration = random.uniform({MIN_RUN_SECONDS}, {MAX_RUN_SECONDS})
except:
    duration = random.uniform({MIN_RUN_SECONDS}, {MAX_RUN_SECONDS})

end_time = time.time() + duration
size = shutil.get_terminal_size((80, 24))
columns = max(20, size.columns)
rows = max(8, size.lines)

def beep():
    try:
        if sys.platform.startswith("win"):
            import winsound
            winsound.Beep(600, 120)
        else:
            sys.stdout.write("\\a")
            sys.stdout.flush()
    except:
        pass

def play_sound():
    try:
        if sys.platform.startswith("win"):
            import winsound
            winsound.Beep(800,150)
            time.sleep(0.07)
            winsound.Beep(650,110)
        else:
            wav = os.environ.get("UM_WAV")
            if wav and os.path.exists(wav):
                for cmd in (["paplay", wav], ["aplay", wav]):
                    try:
                        subprocess.call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        break
                    except:
                        pass
            else:
                sys.stdout.write("\\a")
                sys.stdout.flush()
    except:
        pass

# ---------------- New Animations ----------------
def matrix_mode():
    chars = "01"
    positions = [0] * columns
    colors = ["32","31","34","35","36","33"]
    while time.time() < end_time:
        line = ""
        for i in range(columns):
            if positions[i] == 0 and random.random() < 0.04:
                positions[i] = 1
            if positions[i] > 0:
                color = random.choice(colors)
                line += f"\\033[1;{{color}}m" + random.choice(chars) + "\\033[0m"
                positions[i] += 1
                if positions[i] > random.randint(5,18):
                    positions[i] = 0
            else:
                line += " "
        print(line)
        sys.stdout.flush()
        time.sleep(0.04)

def glitch_mode():
    chars = "!@#$%^&*01"
    colors = ["31","33","35","36","32","34"]
    while time.time() < end_time:
        s = ""
        for _ in range(columns):
            if random.random() < 0.28:
                s += f"\\033[1;{{random.choice(colors)}}m" + random.choice(chars) + "\\033[0m"
            else:
                s += " "
        if random.random() < 0.06:
            banner = " SYSTEM GLITCH " + ("#" * random.randint(5,20))
            mid = max(0, columns//2 - len(banner)//2)
            s = " " * mid + f"\\033[1;31m{{banner}}\\033[0m" + s[len(banner)+mid:]
        print(s)
        sys.stdout.flush()
        time.sleep(0.03)

def flash_mode():
    colors = ["41","42","43","44","45","46","47","31","32","33","34","35","36"]
    while time.time() < end_time:
        color = random.choice(colors)
        print(f"\\033[1;{{color}}m" + (" " * columns) + "\\033[0m")
        time.sleep(0.08)
        for _ in range(3):
            line = ""
            for _ in range(columns):
                if random.random() < 0.12:
                    line += f"\\033[1;3{{random.randint(0,7)}}m" + random.choice('01!@#') + "\\033[0m"
                else:
                    line += " "
            print(line)
            time.sleep(0.05)

def rainstorm_mode():
    chars = "01!@#$%^&*"
    drops = [random.randint(0, rows) for _ in range(columns)]
    colors = ["32","36","33","35","31","34"]
    while time.time() < end_time:
        line = ""
        for i in range(columns):
            if random.random() < 0.1:
                drops[i] = 0
            if drops[i] < rows:
                line += f"\\033[1;{{random.choice(colors)}}m" + random.choice(chars) + "\\033[0m"
                drops[i] += 1
            else:
                line += " "
        print(line)
        time.sleep(0.05)

def fire_mode():
    colors = ["31","33","91","93"]
    while time.time() < end_time:
        line = "".join(f"\\033[1;{{random.choice(colors)}}m" + random.choice("!@#01") + "\\033[0m" for _ in range(columns))
        print(line)
        time.sleep(0.05)

def typing_mode():
    code_lines = [
        "for i in range(10):",
        "    print('Hacking simulation...')",
        "    time.sleep(0.1)",
        "print('Complete!')"
    ]
    while time.time() < end_time:
        for line in code_lines:
            print(line)
            time.sleep(random.uniform(0.08, 0.18))
        break

def warning_mode():
    msgs = ["!!! SYSTEM WARNING !!!","!!! CPU OVERLOAD !!!","!!! MALWARE DETECTED !!!"]
    while time.time() < end_time:
        msg = random.choice(msgs)
        color = random.choice(["31","33","91","93"])
        print(f"\\033[1;{{color}}m{{msg.center(columns)}}\\033[0m")
        time.sleep(0.2)

def cpu_mode():
    while time.time() < end_time:
        usage = random.randint(10,99)
        bar = "#" * (usage // 3) + "-" * (33 - usage // 3)
        print(f"CPU: [{{bar}}] {{usage}}%")
        time.sleep(0.15)

def colorcycle_mode():
    colors = ["31","32","33","34","35","36","91","92","93","94","95","96"]
    text = " ULTIMATE MATRIX PRO "
    while time.time() < end_time:
        line = "".join(f"\\033[1;{{random.choice(colors)}}m{{c}}\\033[0m" for c in text* (columns//len(text)+1))
        print(line[:columns])
        time.sleep(0.1)

def hacker_mode():
    steps = [
        "Scanning network for hosts...",
        "Brute forcing ssh... (simulation)",
        "Uploading payload... (fake)",
        "Dumping firewall rules..."
    ]
    for s in steps:
        print("\\033[1;33m" + s + "\\033[0m")
        time.sleep(random.uniform(0.5,1.3))
    while time.time() < end_time:
        matrix_mode()
        break

def error_mode():
    errors = ["[ERROR] Fatal exception","[WARN] Disk read failed","[FATAL] Thread crash"]
    while time.time() < end_time:
        if random.random()<0.4:
            print("\\033[1;31m" + random.choice(errors) + "\\033[0m")
        else:
            s = ''.join(random.choice("01!@#abcdefghijklmnopqrstuvwxyz") for _ in range(columns//2))
            print("\\033[1;35m" + s + "\\033[0m")
        time.sleep(0.12)

def boot_mode():
    print("Boot sequence simulation...")
    time.sleep(1)
    while time.time() < end_time:
        matrix_mode()
        break

# ---------------- Main runner ----------------
try:
    play_sound()
    if mode=="matrix": matrix_mode()
    elif mode=="glitch": glitch_mode()
    elif mode=="flash": flash_mode()
    elif mode=="boot": boot_mode()
    elif mode=="hacker": hacker_mode()
    elif mode=="error": error_mode()
    elif mode=="rainstorm": rainstorm_mode()
    elif mode=="fire": fire_mode()
    elif mode=="typing": typing_mode()
    elif mode=="warning": warning_mode()
    elif mode=="cpu": cpu_mode()
    elif mode=="colorcycle": colorcycle_mode()
    else: matrix_mode()
except KeyboardInterrupt:
    pass
"""

# -----------------------------
# Function to choose mode dynamically
# -----------------------------
def choose_mode():
    r = random.random()
    cumulative = 0
    for mode, prob in PROB_MODE.items():
        cumulative += prob
        if r < cumulative:
            return mode
    return "matrix"  # fallback if no other selected

# -----------------------------
# Utilities to open terminals
# -----------------------------
def open_terminal_process(child_script_path, mode, width=None, height=None, x=None, y=None, wav=None):
    env = os.environ.copy()
    env["UM_DURATION"] = str(random.uniform(MIN_RUN_SECONDS, MAX_RUN_SECONDS))
    if wav:
        env["UM_WAV"] = wav

    if sys.platform.startswith("win"):
        cols = width or random.randint(60,120)
        lines = height or random.randint(20,40)
        python_cmd = f'python "{child_script_path}" {mode}'
        cmd = ['cmd.exe', '/c', f'start "" cmd /k "mode con: cols={cols} lines={lines} & {python_cmd} & exit"']
        try:
            return subprocess.Popen(cmd, env=env, shell=False)
        except:
            return None
    else:
        cols = width or random.randint(60,120)
        lines = height or random.randint(20,40)
        posx = x or random.randint(0,300)
        posy = y or random.randint(0,200)
        geometry = f"{cols}x{lines}+{posx}+{posy}"
        terminal_variants = [
            ["gnome-terminal", f"--geometry={geometry}", "--", "python3", child_script_path, mode],
            ["konsole", f"--geometry", geometry, "-e", "python3", child_script_path, mode],
            ["xfce4-terminal", f"--geometry={geometry}", "-e", "python3", child_script_path, mode],
            ["xterm", "-geometry", geometry, "-e", f"python3 {child_script_path} {mode}"],
            ["mate-terminal", f"--geometry={geometry}", "-e", "python3", child_script_path, mode],
            ["lxterminal", f"--geometry={geometry}", "-e", "python3", child_script_path, mode],
        ]
        for cmd in terminal_variants:
            try:
                return subprocess.Popen(cmd, env=env)
            except FileNotFoundError:
                continue
            except:
                continue
        return None

# -----------------------------
# Prepare child script file
# -----------------------------
def write_child_script():
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode="w", encoding="utf-8")
    tmp.write(CHILD_TEMPLATE)
    tmp.flush()
    tmp.close()
    # ensure executable bit on unix
    try:
        os.chmod(tmp.name, 0o755)
    except:
        pass
    return tmp.name

# -----------------------------
# Sound helper (controller may optionally play ambient sounds)
# -----------------------------
def play_ambient_sound():
    if not SOUND_ENABLED:
        return
    try:
        if sys.platform.startswith("win"):
            import winsound
            winsound.Beep(700, 120)
        else:
            # try to run system bell
            sys.stdout.write("\a")
            sys.stdout.flush()
    except:
        pass

# -----------------------------
# Main controller loop
# -----------------------------
def main_loop():
    child_script = write_child_script()  # same as before
    print("Pro Ultimate Matrix Prank — started. Press Ctrl+C to stop.")
    print("Child script:", child_script)
    try:
        while True:
            idle = get_idle_seconds()
            threshold = IDLE_THRESHOLD_SECONDS + random.uniform(-3,4)
            if idle >= threshold:
                num_to_open = random.randint(MIN_OPEN, MAX_TERMINALS)
                if random.random() < 0.25:
                    num_to_open = random.randint(1, max(1,num_to_open//2))
                print(f"[cycle] user idle {idle:.1f}s >= {threshold:.1f}s -> opening {num_to_open} terminals...")

                processes = []
                wav = None
                local_wav = os.path.join(os.path.dirname(__file__), "prank.wav")
                if os.path.exists(local_wav):
                    wav = local_wav

                for _ in range(num_to_open):
                    mode = choose_mode()
                    width = random.randint(50,120)
                    height = random.randint(18,48)
                    x = random.randint(0,300)
                    y = random.randint(0,200)
                    p = open_terminal_process(child_script, mode, width, height, x, y, wav)
                    if p:
                        processes.append((p, mode))
                    time.sleep(random.uniform(0.12,0.7))

                if SOUND_ENABLED:
                    play_ambient_sound()

                run_time = random.uniform(MIN_RUN_SECONDS, MAX_RUN_SECONDS)
                start = time.time()
                while time.time()-start < run_time:
                    if RANDOM_OPEN_CLOSE and processes:
                        if random.random() < 0.08:
                            idx = random.randrange(len(processes))
                            p, pmode = processes.pop(idx)
                            try:
                                if sys.platform.startswith("win"):
                                    subprocess.Popen(["taskkill","/F","/T","/PID",str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                                else:
                                    p.terminate()
                            except:
                                pass
                    time.sleep(0.4)

                for p, pmode in processes:
                    try:
                        if sys.platform.startswith("win"):
                            subprocess.Popen(["taskkill","/F","/T","/PID",str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        else:
                            p.terminate()
                    except:
                        pass

                print(f"[cycle] closed terminals. Waiting {CYCLE_PAUSE_SECONDS}s before next cycle.")
                time.sleep(CYCLE_PAUSE_SECONDS + random.uniform(0,2.2))
            else:
                time.sleep(1.0)
    except KeyboardInterrupt:
        print("\nStopping Pro prank... cleaning up.")
        try:
            os.unlink(child_script)
        except:
            pass
        print("Done. Goodbye.")

if __name__ == "__main__":
    main_loop()

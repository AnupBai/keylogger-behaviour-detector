<div align="center">

# 🕵️ Keylogger Behaviour Detector

### Can a script spot a key logger just by reading its code?

![Python](https://img.shields.io/badge/Python-3.8--3.13-3776AB?logo=python&logoColor=white)
![Kali](https://img.shields.io/badge/Kali-Linux-557C94?logo=kalilinux&logoColor=white)
![Purpose](https://img.shields.io/badge/Purpose-Education-orange)

[Flow](#-flow-diagram) •
[Try it](#-try-it) •
[Quiz](#-will-it-get-flagged) •
[Limitations](#-limitations)

</div>

---

> ⚠️ **For learning only.** The demo records keys typed **inside its own window**, nothing else.
> Never record anyone's typing without their permission.

## 🧩 What's inside

| File | What it does |
|---|---|
| `keyloggerscript.py` | A small window that logs the keys you type in its text box to `keystrokes.txt` |
| `detector_keyloggerscript.py` | Reads that script **without running it** and reports suspicious imports and text |

## 🔄 Flow diagram

```mermaid
flowchart TD
    A([Run the detector]) --> B[Read keyloggerscript.py]
    B --> C[Parse it into a syntax tree]
    C --> D{Next node}
    D -->|Import| E{Name has a keyword?}
    D -->|Text string| F{Text has a keyword?}
    D -->|Anything else| D
    E -->|Yes| G[🚩 Suspicious import]
    F -->|Yes| H[🚩 Suspicious string]
    E -->|No| D
    F -->|No| D
    G --> D
    H --> D
    D -->|No nodes left| I([Done])
```

**Keywords:** `pynput`, `keyboard`, `Listener`, `on_press`, `on_release`, `keystrokes.txt`

## 🚀 Try it

```bash
git clone https://github.com/AnupBai/keylogger-behaviour-detector.git
cd keylogger-behaviour-detector
```

> 🪟 **On Windows?** Use `python` in place of `python3`, and `type keystrokes.txt` in place of `cat keystrokes.txt`.

**Step 1: run the detector**

```bash
python3 detector_keyloggerscript.py
```

<details>
<summary>👀 Show the expected output</summary>

```text
Suspicious string: Type inside this window to test keyboard events
Suspicious string: keystrokes.txt
```

Python 3.12 and 3.13 may also print `DeprecationWarning` lines.
</details>

**Step 2: run the demo window** (optional, needs a desktop session)

```bash
python3 keyloggerscript.py
cat keystrokes.txt
```

<details>
<summary>🔧 Getting "No module named tkinter"?</summary>

```bash
sudo apt install python3-tk
```
</details>

## 📸 Sample run

![Detector output in Windows PowerShell, showing deprecation warnings and two suspicious strings](screenshots/detector-output.png)

The last two lines are the detector's findings. The lines above them are deprecation warnings.

## 🎯 Will it get flagged?

Guess first, then click.

<details>
<summary><code>from pynput import keyboard</code></summary>
<br>

🚩 **Yes.** The imported name `keyboard` is a keyword.
</details>

<details>
<summary><code>open("keystrokes.txt", "a")</code></summary>
<br>

🚩 **Yes.** The file name is a keyword.
</details>

<details>
<summary><code>keyboard.Listener(on_press=handler)</code></summary>
<br>

🙈 **No.** The detector checks imports and text strings, not function calls.
</details>

<details>
<summary><code>"Press any key on your keyboard"</code></summary>
<br>

🚩 **Yes**, even though it is harmless. This is a **false positive**.
</details>

## 🚧 Limitations

- A flag is a hint to look closer, **not proof** of a key logger.
- Function calls and names such as `keyboard.Listener` are not checked.
- In `from pynput import x`, the module name `pynput` is not checked.
- The file to scan is fixed as `keyloggerscript.py`.
- It uses `ast.Str`, which Python 3.14 removed, so it needs Python 3.13 or older.

## 🗺️ Roadmap

- [ ] Detect calls such as `keyboard.Listener`
- [ ] Check the module name in `from ... import`
- [ ] Support Python 3.14
- [ ] Choose the file to scan from the command line

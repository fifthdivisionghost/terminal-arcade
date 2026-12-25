<div align="center">

# 🕹️ Terminal Arcade

**Three small terminal games: guess the number, rock paper scissors and hangman.**

<a href="https://github.com/fifthdivisionghost/terminal-arcade/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/terminal-arcade/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-facc15?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-facc15?style=flat-square">

<img src="assets/demo.svg" alt="Terminal Arcade running in a terminal">

</div>

## ✨ Features

- Guess the number with higher and lower hints in seven tries
- Rock paper scissors, first to two wins
- Hangman with six lives, and a win count when you quit

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/terminal-arcade.git
cd terminal-arcade
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`while loops` · `random` · `Sets` · `Functions in a dictionary` · `break and continue`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`games.py`](games.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_games.py`](test_games.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.

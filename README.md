# Project Euler

Personal solutions to [Project Euler](https://projecteuler.net/) problems, written for readability and public sharing (problems 1–100). Coding done in Cursor IDE. 

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt   # if needed
```

## Run a solution

```bash
.venv/bin/python problems/euler_0000.py
```

## Structure

- `problems/euler_NNNN.py` — four-digit problem number (e.g. `euler_0000` = Problem Zero, `euler_0001` = PE problem 1)
- Solutions target Project Euler's [one-minute rule](https://projecteuler.net/about)

## What's on GitHub vs local

This repo is **solutions only**. Scripts under `problems/` use the Python standard library unless `requirements.txt` lists an exception — you can clone and run them without Manim or other video tooling.

Video production (Manim scenes, storyboards, renders, Camtasia assembly) stays **local only** and is not tracked in git.

## Note on publishing

Problems 1–100 may be shared publicly. Project Euler asks that solutions to **problem 101 and beyond** not be published on the open internet.

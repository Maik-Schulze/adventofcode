# Advent of Code

My solutions for [Advent of Code](https://adventofcode.com), written as small Python programs. Started in 2026.

## Layout

Every year gets a folder, and every puzzle day gets its own folder inside it:

```
2026/
    Day 1/
        solution.py
        input
    Day 2/
        ...
run.py
template.py
```

`solution.py` reads the puzzle input from the `input` file next to it and prints the answers for both parts. Puzzle inputs are not committed, since Advent of Code asks people not to share them.

## Running

```
python run.py           # pick a year and a day
python run.py 2026      # pick a day from 2026
python run.py 2026 5    # run day 5 of 2026 directly
```

If a day folder has no `solution.py` yet, `run.py` creates one from `template.py`. Entering `new` at the day prompt sets up the next day, and entering a year that has no folder yet creates it.

Requires Python 3.10 or newer, no extra packages.

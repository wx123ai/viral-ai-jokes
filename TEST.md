# TEST.md — local tests

## Run

```sh
cd ~/workspace/makefun/viral-ai-jokes
rm -rf /tmp/out1 /tmp/out2
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # byte-identical
python3 -m py_compile main.py
```

## Results (2026-12-07, local)

- Run 1 and run 2: both wrote the exact joke, `cmp` byte-identical.
- `/tmp/out1/entry.txt`: exactly 98 characters, 98 bytes UTF-8, one line,
  no trailing newline, not whitespace-only — inside the gate's 1–280
  characters.
- Exact text verified byte-for-byte against the brief:
  `I told the AI to be more human, so now it confidently gives wrong answers and calls it experience.`
- `python3 -m py_compile main.py`: OK.
- `main.py` uses only the Python standard library (`os`, `sys`,
  `pathlib`); no network, no randomness, no clock.
- No local grade for this bounty: the server grades the entry.

#!/usr/bin/env python3
"""Make.fun entry: It Works on My Machine: One Line Excuse.

Writes exactly one excuse, one line, to output/entry.txt.
Runs twice must produce identical bytes: fixed string only,
no random, no time, no network, no environment input.
"""
import os

EXCUSE = "It works on my machine \u2014 the one laptop on Earth where the cache never expires, the timezone is 'demo', and the CEO watched the client click Pay twice at 9:04 a.m."
# 163 characters, 1 line, within the 200-character gate; one concrete scene
# (cache that never expires, timezone 'demo', double-clicked Pay) plus one
# exact hour (9:04 a.m.) and one exact person watching (the CEO).

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(EXCUSE + "\n")
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()

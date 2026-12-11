"""The whole story in one run. This is the thing you show people.

Run:  python demo.py

It sets up the exam, ships 500 locked papers, refuses a release with only two
trustees, releases centre 214 with three, opens that paper at the centre, then
takes a leaked copy of it and works out where it came from.
"""

import os
import shutil
import subprocess
import sys


def run(*args):
    print(f"\n$ python {' '.join(args)}", flush=True)
    subprocess.run([sys.executable, *args], check=True)


def page_from(path, out, keep=40, edit=(5, 12)):
    """Take the first page of a paper and change two questions, like a real leak."""
    body = open(path).read().splitlines()[2:][:keep]
    body[edit[0]] = f"{edit[0] + 1}. Which planet in the solar system has the most moons?"
    body[edit[1]] = f"{edit[1] + 1}. Name the largest desert in Asia."
    with open(out, "w") as f:
        f.write("GHOST PAPER\n\n" + "\n".join(body) + "\n")


def main():
    shutil.rmtree("data", ignore_errors=True)
    os.makedirs("data/opened", exist_ok=True)

    print("=" * 70, flush=True)
    print("1. Weeks before the exam: build the papers and ship them locked")
    print("=" * 70, flush=True)
    run("distribute.py", "--centres", "500")

    print("\n" + "=" * 70, flush=True)
    print("2. Exam morning: trustees reply on WhatsApp. Two is not enough")
    print("=" * 70, flush=True)
    run("release.py", "--centre", "214", "--yes", "1", "2")

    print("\n" + "=" * 70, flush=True)
    print("3. Three trustees said yes, so centre 214 gets its code")
    print("=" * 70, flush=True)
    run("release.py", "--centre", "214", "--yes", "1", "3", "4")

    print("\n" + "=" * 70, flush=True)
    print("4. At the centre: no internet, just the code and the file it has")
    print("=" * 70, flush=True)
    run("open_paper.py", "--centre", "214",
        "--code-file", "data/release/centre-214.code.txt",
        "--show", "6", "--out", "data/opened/centre-214.txt")

    print("\n" + "=" * 70, flush=True)
    print("5. A page leaks. Two questions on it were changed. Where did it come from?")
    print("=" * 70, flush=True)
    page_from("data/opened/centre-214.txt", "/tmp/leaked.txt")
    run("leak_check.py", "/tmp/leaked.txt")

    print("\n" + "=" * 70, flush=True)
    print("6. Same check on an untouched leak from a different centre")
    print("=" * 70, flush=True)
    run("release.py", "--centre", "377", "--yes", "2", "4", "5")
    run("open_paper.py", "--centre", "377",
        "--code-file", "data/release/centre-377.code.txt",
        "--show", "0", "--out", "data/opened/centre-377.txt")
    run("leak_check.py", "data/opened/centre-377.txt")

    print("\nDone. Every centre got the same 90 questions in its own order, "
          "and the order is what named the centre.")


if __name__ == "__main__":
    main()

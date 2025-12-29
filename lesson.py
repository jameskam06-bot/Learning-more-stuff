#!/usr/bin/env python3
import sys

print("\nWelcome to the short interactive Python lesson!")
print("We'll cover variables, math, control flow, loops, and functions.")
print("Type answers and press Enter. If you get stuck, just press Enter to skip.\n")

# 1 — Variables and strings
name = input("1) What's your name? ")
if not name:
    name = "Friend"
print(f"Hello, {name}! Nice to meet you.")

# 2 — Numbers and arithmetic
num = input("\n2) Enter a number (like 7): ")
try:
    n = float(num)
    print(f"Great — {n} plus 10 is {n + 10}.")
except Exception:
    print("That's okay — we'll skip arithmetic if you didn't enter a number.")

# 3 — Control flow (if)
guess = input("\n3) Guess a secret number between 1 and 5: ")
secret = 3
try:
    g = int(guess)
    if g == secret:
        print("Nice! You guessed it.")
    else:
        print(f"Not this time — the secret was {secret}.")
except Exception:
    print("No guess entered — moving on.")

# 4 — Loops
count = input("\n4) Enter a small positive integer to count up to (like 3): ")
try:
    c = int(count)
    if c > 0:
        print("Counting:")
        for i in range(1, c + 1):
            print(i)
    else:
        print("Please try a positive number next time.")
except Exception:
    print("Skipping counting.")

# 5 — Functions
print("\n5) Functions are reusable pieces of code.")
print("Example: we'll define a function that greets you several times.")

def repeat_greet(who, times=3):
    for _ in range(times):
        print(f"Hi {who}!")

repeat_greet(name, times=2)

# 6 — Try a tiny challenge
print("\nMini-challenge: Make a guess and I'll tell you if it's even or odd.")
val = input("Enter an integer (or press Enter to skip): ")
try:
    v = int(val)
    if v % 2 == 0:
        print(f"{v} is even.")
    else:
        print(f"{v} is odd.")
except Exception:
    print("Skipped the mini-challenge.")

print("\nWell done! You've completed the quick lesson.")
print("Next suggestions:")
print("- Try editing this file and re-running it.")
print("- Build a tiny project: calculator, to-do list, or number guessing game.")
print("- When ready, I can guide you through installing VS Code, extensions, or git.")

# End
print("\nLesson finished. Goodbye!\n")
sys.exit(0)

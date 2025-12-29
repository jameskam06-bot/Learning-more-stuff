#!/usr/bin/env python3
"""
Simple number guessing game for beginners.
Run: python3 guessing_game/main.py
"""
import random

def play():
    print("Welcome to Guessing Game!")
    name = input("What's your name? ")
    if not name:
        name = "Player"
    print(f"Hi {name}! I'm thinking of a number between 1 and 20.")
    secret = random.randint(1, 20)
    attempts = 0
    while True:
        guess = input("Take a guess (or type 'quit' to exit): ")
        if guess.strip().lower() in ("q", "quit", "exit"):
            print(f"Goodbye, {name}! The number was {secret}.")
            return
        try:
            g = int(guess)
        except ValueError:
            print("Please enter a whole number between 1 and 20.")
            continue
        attempts += 1
        if g == secret:
            print(f"Nice! You guessed the number in {attempts} attempts.")
            break
        elif g < secret:
            print("Too low — try a higher number.")
        else:
            print("Too high — try a lower number.")
    print("Thanks for playing!")

if __name__ == '__main__':
    play()

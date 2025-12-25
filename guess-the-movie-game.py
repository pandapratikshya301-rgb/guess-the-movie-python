# -*- coding: utf-8 -*-
"""
Created on Thu Dec 25 21:05:52 2025

@author: patik
"""

import random

movies = [
    'welcome', 'golmaal', 'wednesday', 'revengers', 'dangal',
    'krishna cottage', 'akkanda', 'kantara', 'taare zameen par',
    'dhurandhar', 'mahabharat', 'bahubali', 'ra one',
    'ramayana', 'mela', 'kabhi khushi kabhi ghum'
]

MAX_ATTEMPTS = 7


def create_question(movie):
    qn = ""
    for ch in movie:
        if ch == ' ':
            qn += ' '
        else:
            qn += '*'
    return qn


def unlock(old_qn, movie, letter):
    new_qn = ""
    for i in range(len(movie)):
        if movie[i] == letter:
            new_qn += letter
        else:
            new_qn += old_qn[i]
    return new_qn


def play_turn(player):
    movie = random.choice(movies)
    qn = create_question(movie)
    attempts = MAX_ATTEMPTS
    used_letters = []

    print("\n", player, "your turn")
    print("Movie:", qn)

    while attempts > 0:
        letter = input("Enter a letter: ").lower()

        if len(letter) != 1 or not letter.isalpha():
            print("Please enter only one alphabet")
            continue

        if letter in used_letters:
            print("Letter already used")
            continue

        used_letters.append(letter)

        if letter in movie:
            qn = unlock(qn, movie, letter)
            print("Correct:", qn)
        else:
            attempts -= 1
            print("Wrong! Attempts left:", attempts)

        if '*' not in qn:
            print("You completed the movie name!")
            break

        choice = input("Press 1 to guess movie or 2 to continue: ")
        if choice == '1':
            guess = input("Your answer: ")
            if guess == movie:
                print("Correct guess!")
                return True
            else:
                print("Wrong guess")

    print("Movie was:", movie)
    return False


def play():
    print("Movie Guessing Game")

    p1 = input("Enter Player 1 name: ")
    p2 = input("Enter Player 2 name: ")

    score1 = 0
    score2 = 0
    turn = 0

    while True:
        if turn % 2 == 0:
            if play_turn(p1):
                score1 += 1
        else:
            if play_turn(p2):
                score2 += 1

        print("\nScores")
        print(p1, ":", score1)
        print(p2, ":", score2)

        again = input("Play next round? (y/n): ")
        if again != 'y':
            print("Thanks for playing")
            break

        turn += 1


play()

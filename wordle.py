"""
**********************************
CS1026A Fall 2025
Assignment 2: Wordle 
Created By: Eric Zhong
Student ID: ezhong7
Student Number: 251500909
File Created: October 18, 2025
**********************************
This program emulates the game of Wordle. A player can choose a random word or input their own word, then has 6 attempts to guess, with feedback given after each incorrect word guessed.
"""
#import random word function
from randwords import *

#this function prompts for a guess and checks if its valid otherwise will return -1
def guess_word(length): 
    word_guess = input("Please guess a word with length {}: ".format(length))
    if len(word_guess)!=length:
        print("Incorrect length")
        return -1
    return word_guess.upper()    

#this function checks the guess and provides the correspoding feedback which letters are correct, misplaced, or incorrect
def check_guess(guess, actual): 
    feedback = ""
    if guess == -1: #if the guess was invalid just return empty feedback
        return feedback
    #now i will split up the sorting, first mark everything that is perfectly correct
    for c in range (len(guess)): #goes through every character in the guess
        if guess[c] == actual[c]: #if the character matches perfectly then it adds the character to feedback as is (with the real letter as a placeholder)
            feedback += guess[c]
        elif guess[c] not in actual: #if the guessed character is not in the actual word then just add a no straight up
            feedback += "^"
        else: #otherwise it will add a placeholder "p"
            feedback += "p"

    #at this point, all the correct and incorrect letters are in their corresponding spot, and "partials" (incorrect location) are marked as "p"
    #now i want to sort through the placeholders and determine if they are valid partials or extra partials that should be ^
    for c in range (len(guess)): #goes through every character in the guess searching for the place holders
        if feedback[c] == "p": 
            if feedback.count(guess[c]) == actual.count(guess[c]): #compares the # of times the guessed character appears in feedback vs actual
                #if the number of times the guessed character appears in feedback is equal to the number of times 
                #it appears in actual word then that means that due to the previous loop making the corrects the actual character, 
                #they are all in the correct places, therefore all other placeholders are useless and should be ^
                feedback = feedback[:c] + "^" + feedback[c+1:] #replaces the placeholder with an ^

            #that was the easy case, now for the hard case
            elif guess.count(guess[c]) > actual.count(guess[c]): #if the guessed character appears more in the guess than the word we need remove the excess partials 
                count = actual.count(guess[c]) #counts how many times the character appears in the actual word
                for l in range(len(guess)): #will go through each letter only looking at the current character
                    if guess[l] in actual and guess[l] == guess[c] and feedback[l] != actual[l]: 
                        #if the character at index l is in the actual word, matches the currect guessed character and is NOT the actual character
                        #pretty much counts the partials from left to right, 
                        if count != 0:
                            feedback = feedback[:l] + "p" + feedback[l+1:]
                            count-=1
                        else: #until it uses up all the valid partials, then starts making them "^"
                            feedback = feedback[:l] + "^" + feedback[l+1:]
                    elif feedback[l] == actual[l]: #in the niche case the character is actually correct, reduce the number of partials needed
                        count-=1
    for i in range(len(feedback)): #this final loop just replaces the placeholders with the correct symbols
        if feedback[i] == "p":
            feedback = feedback[:i] + "*" + feedback[i+1:]
        elif feedback[i] == actual[i]:
            feedback = feedback[:i] + "!" + feedback[i+1:]
    return feedback


def play_game(actual=""):
    #variables and constants
    MAXGUESS = 6
    num_guesses = 0

    if actual == "": #if no actual word is given, find a random word from the python list
        actual = get_rand_word() #thank you Mr. Sarlo for this function
    actual = actual.upper() #makes the actual word uppercase just for simplification

    #intro screen
    print("Welcome to Wordle!")
    print("Guess #%d:" % (num_guesses+1)) #i use a +1 because i start the guesses at 0 to simplify cancelling an invalid guess

    #prompts user to guess
    player_guess = guess_word(len(actual))
    print(check_guess(player_guess, actual)) #prints the feedback from the check_guess function which compares the guess to the actual word
    if player_guess != -1: #if the guess was NOT INVALID, then it counts as a try
        num_guesses +=1

    #now we just loop until the player wins or runs out of tries
    while player_guess != actual and num_guesses < MAXGUESS: #while the player hasnt won and has attempts left it loops
        print("Guess #%d:" % (num_guesses+1)) 
        player_guess = guess_word(len(actual)) #prompts user to guess
        print(check_guess(player_guess, actual)) #checks the guess and provides feedback
        if player_guess != -1: #if the guess was NOT INVALID, then it counts as a try
            num_guesses +=1
    #at the end of the loop they either ran out of tries or won, so we check if the guess ended up matching or not
    if player_guess == actual:
        print("You won!")
    #the only other option is them running out of tries
    else:
        print("You lost.", "The word was", actual)
    

#play_game("mommy")


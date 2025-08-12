import random

# Create a word bank to choose from
word_bank = ['rizz', 'mn', 'ohio', 'sigma', 'tiktock', 'love', 'lion']

# Randomly select a word from the word bank
word = random.choice(word_bank)

guessed_word = ['_'] * len(word)

# the number of allowed wrong attempts
tries = 10

# Game loop
while tries > 0:
    # current progress
    print('\nCurrent word: ' + ' '.join(guessed_word))

    guess = input('Guess a letter: ').lower()

    # Track whether the guess updated the word
    correct_guess = False

    # Check if the guessed letter is in the word and update guessed_word
    for i in range(len(word)):
        if word[i] == guess and guessed_word[i] == '_':
            guessed_word[i] = guess
            correct_guess = True

    if correct_guess:
        print('Great guess!')
    else:
        tries -= 1
        print('Wrong guess! Attempts left: ' + str(tries))

    # Check if the word has been completely guessed
    if '_' not in guessed_word:
        print('\nCongratulations!! You guessed the word: ' + word)
        break

# If user runs out of attempts and hasn't guessed the word
if tries == 0 and '_' in guessed_word:
    print('\nYou\'ve run out of attempts! The word was: ' + word)

import re
import pandas as pd


####### VARIABLES #########
position_to_test = 8
number_of_letters_in_word = 9
left_letter = 's'
right_letter = 'z'
###########################

def regexStringMaker(string_length, position_to_test, letter_to_test):
    regex_string = ""
    for _ in range(string_length):
        if len(regex_string) == position_to_test - 1:
            regex_string += letter_to_test
        else: regex_string += "."
    return regex_string

def findWordsByRegex(word_list, pattern):
    filtered_list = []
    for word in word_list:
        if re.search(pattern, word):
            filtered_list.append(word)
    return filtered_list

def delete_char_at_position(input_string, position):
    if not (0 <= position < len(input_string)):
        raise IndexError("Position is out of bounds for the given string.")
    return input_string[:position] + input_string[position+1:]

########## BUSINESS LOGIC #########

modified_position = position_to_test - 1

# Download the scrabble words list
df = pd.read_csv('scrabble_words.txt', sep=" ", header=None)
word_list = df[0]

word_list_lower = []

english_words = set()

# No caps
for word in word_list:
    if isinstance(word, str) and len(word) == number_of_letters_in_word:
        english_words.add(word.lower())
        
left_regex = regexStringMaker(number_of_letters_in_word, position_to_test, left_letter)
right_regex = regexStringMaker(number_of_letters_in_word, position_to_test, right_letter)

left_list = findWordsByRegex(english_words, left_regex)
right_list = findWordsByRegex(english_words, right_regex)

# Delete the position to compare in string in each list
modified_left = []
modified_right = []

for word in left_list:
    if isinstance(word, str):
        modified_left.append(delete_char_at_position(word, modified_position))

for word in right_list:
    if isinstance(word, str):
        modified_right.append(delete_char_at_position(word, modified_position))

# Compare lists for matches. Print matches.
for word in modified_left:
    if word in modified_right:
        print(word)
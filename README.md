Assignment: https://github.com/Tech-at-DU/ACS-2130-Core-Data-Structures/blob/master/Projects/WordJumble/README.md

# Solved
- Using the word jumble functions:
- print(unjumble_word('TEFON', words_codes)) # -> __often__
- print(unjumble_word('SOKIK', words_codes)) # -> __kiosk__
- print(unjumble_word('NIUMEM', words_codes)) # -> __immune__
- print(unjumble_word('SICONU', words_codes)) # -> __cousin__
- Final from the other words:
- print(unjumble_word('TNKISNSI', words_codes)) # -> sinksint in-sksint sintks, stinks -> in-stinks
- Last word: __in-stinks__?

# What, How, Why?
Word Jumble functions turns each word into a 26 digit number with each digit representing the count of how many times a letter appeared. The last digit is for hypens. It logs it into dictionary where new words can be transformed into the digitized code and looked up in the dictionary. Idea taken from binary mechanics and dictionary uses.
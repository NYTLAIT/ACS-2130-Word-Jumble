import json

def digitize_word(word):
    '''Translate word into 26 digit number corresponding to letter count'''
    digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for char in word:
        if char == '-':
            digits[-1] += 1
        else:
            index = ord(char.lower()) - ord('a')
            digits[index] += 1

    digits = [str(digit) for digit in digits]
    return ''.join(digits)


def create_digitized_word_map():
    '''Create a json file of digitized words of mac and linux built in words file and return the dictionary'''
    # Turn words in the built in file into a list
    with open('/usr/share/dict/words', 'r', encoding='utf-8') as infile:
        raw = infile.read()
        words = [word.strip() for word in raw.split('\n')]
        words.pop()

    # Turn each word into a 26 digit number and log into dictionary
    words_codes = {}
    for word in words:
        word_code = digitize_word(word)

        if not words_codes.get(word_code):
            words_codes[word_code] = []

        words_codes[word_code].append(word)

    # Create json file to dump the words_codes
    with open('words_codes.json', 'w', encoding='utf-8') as outfile:
        json.dump(words_codes, outfile, indent=4)

    return words_codes


def load_digitized_word_map():
    '''Load created json dictionary of word digits'''
    with open('words_codes.json', 'r', encoding='utf-8') as infile:
        return json.load(infile)


def unjumble_word(word, words_codes):
    '''Find words in max built in words file that match letters counts of given word'''
    word_code = digitize_word(word)
    if words_codes.get(word_code):
        return words_codes[word_code]
    else:
        print('No word found')

if __name__ == '__main__':
    # create_digitized_word_map()
    words_codes = load_digitized_word_map()
    print(unjumble_word('ccsenter', words_codes))
    print(unjumble_word('DGO', words_codes))  # --> ['DOG', 'GOD']
    print(unjumble_word('CDEO', words_codes))  # --> ['CODE', 'COED']
    print(unjumble_word('ILST', words_codes))  # --> ['LIST', 'SILT', 'SLIT']
    print(unjumble_word('EILNST', words_codes))  # --> ['ENLIST', 'LISTEN', 'SILENT', 'TINSEL']
    print(unjumble_word('ERCDEPI', words_codes))
    print(unjumble_word('TNKISNSI', words_codes))

    print(unjumble_word('TEFON', words_codes)) # -> often
    print(unjumble_word('SOKIK', words_codes)) # -> kiosk
    print(unjumble_word('NIUMEM', words_codes)) # -> immune
    print(unjumble_word('SICONU', words_codes)) # -> cousin

    print(unjumble_word('TNKISNSI', words_codes)) # -> sinksint in-sksint sintks, stinks -> in-stinks



# Idea for phrases: 
# Can lower each number on the index one by one and check corresponding like 2001... -> 1001... has corresponding 1000...
# However that will make it a bit heavy

    





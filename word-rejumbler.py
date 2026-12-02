def digitize_word(word):
    '''Translate word into 26 digit number corresponding to letter count'''
    digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for char in word:
        if char == '-':
            digits[-1] += 1
        else:
            char = char.lower()
            index = ord(char) - ord('a')
            digits[index] += 1

    digits = [str(digit) for digit in digits]
    return ''.join(digits)


def create_digitized_word_map():
    # Turn words in the built in file into a list
    with open('/usr/share/dict/words', 'r') as infile:
        raw = infile.read()
        words = [word.strip().lower() for word in raw.split('\n')]
        words.pop()

    # Turn each word into a 26 digit number and log into dictionary
    words_codes = {}
    for word in words:
        word_code = digitize_word(word)

        if not words_codes.get(word_code):
            words_codes[word_code] = set()

        words_codes[word_code].add(word)

    # Print the dictionary and return
    print(words_codes)
    return words_codes


def unjumble_word(word, words_codes):
    word_code = digitize_word(word)
    if words_codes.get(word_code):
        return words_codes[word_code]
    else:
        print('No word found')

if __name__ == '__main__':
    words_codes = create_digitized_word_map()
    print(unjumble_word('ccsenter', words_codes))
    print(unjumble_word('DGO', words_codes))  # --> ['DOG', 'GOD']
    print(unjumble_word('CDEO', words_codes))  # --> ['CODE', 'COED']
    print(unjumble_word('ILST', words_codes))  # --> ['LIST', 'SILT', 'SLIT']
    print(unjumble_word('EILNST', words_codes))  # --> ['ENLIST', 'LISTEN', 'SILENT', 'TINSEL']
    print(unjumble_word('ERCDEPI', words_codes))
    print(unjumble_word('ERCDEPI', words_codes))
    print(unjumble_word('TNKISNSI', words_codes))

    





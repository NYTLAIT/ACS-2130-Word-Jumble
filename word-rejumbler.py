def digitize_word(word):
    '''Translate word into 26 digit number corresponding to letter count'''
    print(word)
    digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for char in word:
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


    # Turn each word into a 26 digit number
    # Each nunmber represents letter count from a-z
    # e.g. bad = 11010000000000000000000000
    words_codes = {}
    for word in words:
        word_digits = digitize_word(word)

        if not words_codes.get(word_digits):
            words_codes[word_digits] = set()

        words_codes[word_digits].add(word)

    print(words_codes)

create_digitized_word_map()

# ISSSUE: hypens: jean-christophe
    





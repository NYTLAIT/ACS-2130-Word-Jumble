def digitize_word(word):
    '''Translate word into 26 digit number corresponding to letter count'''
    print(word)
    digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for char in word:
        if char == '-':
            digits[-1] += 1
        else: 
            index = ord(char) - ord('a')
            digits[index] += 1
    if len(digits) > 27:
        raise ValueError('More than 9 letters')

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
    # e.g. bad = 110100000000000000000000000
    words_codes = {}
    for word in words:
        word_digits = digitize_word(word)

        if not words_codes.get(word_digits):
            words_codes[word_digits] = set()

        words_codes[word_digits].add(word)
        if len(words_codes[word_digits]) > 4:
            print(words_codes[word_digits])
            raise ValueError('Looks like it working?')

    print(words_codes)

create_digitized_word_map()

# ISSSUE: hypens: jean-christophe
    





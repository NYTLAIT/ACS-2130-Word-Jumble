def digitize_word(word):
    '''Translate word into 26 digit number corresponding to letter count'''
    digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    print(len(digits))
    for char in word:
        index = ord(char) - ord('a')
        digits[index] += 1
    digits = [str(digit) for digit in digits]
    return ''.join(digits)

def create_digitized_word_map():
    # Turn words in the built in file into a list
    with open('/usr/share/dict/words', 'r') as infile:
        raw = infile.read()
        words = [word.strip() for word in raw.split('\n')]
        words.pop()

    # Turn each word into a 26 digit number
    # Each nunmber represents letter count from a-z
    # e.g. bad = 11010000000000000000000000
    words_codes = {}
    example_word = 'example'
    print(digitize_word(example_word))

create_digitized_word_map()
    





def digitize_letter_count(word):
    with open('/usr/share/dict/words', 'r') as infile:
        raw = infile.read()
        words = [word.strip() for word in raw.split('\n')]
        words.pop()

digitize_letter_count('word')
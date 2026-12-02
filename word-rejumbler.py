def digitize_letter_count(word):
    with open('/usr/share/dict/words', 'r') as infile:
        raw_text = infile.read()
        print(raw_text)

digitize_letter_count('word')
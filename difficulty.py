# difficulty.py

def classify_difficulty(sentence):

    word_count = len(sentence.split())

    if word_count < 12:
        return "Easy"

    elif word_count < 22:
        return "Medium"

    else:
        return "Hard"
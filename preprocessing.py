import nltk
import re

nltk.download('punkt')

# =====================================
# CLEAN TEXT
# =====================================

def preprocess_text(text):

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove OCR CAPS garbage
    text = re.sub(

        r'\b[A-Z]{4,}\b',

        ' ',

        text
    )

    # Split sentences
    sentences = nltk.sent_tokenize(text)

    clean_sentences = []

    for sentence in sentences:

        sentence = sentence.strip()

        # =================================
        # SKIP SHORT
        # =================================

        if len(sentence.split()) < 8:
            continue

        # =================================
        # SKIP VERY LONG
        # =================================

        if len(sentence.split()) > 35:
            continue

        # =================================
        # REMOVE TABLE / OCR LINES
        # =================================

        bad_patterns = [

            "fig",
            "table",
            "activity",
            "paheli",
            "boojho",
            "exercise",
            "question",
            "answer"
        ]

        sentence_lower = sentence.lower()

        skip = False

        for pattern in bad_patterns:

            if pattern in sentence_lower:

                skip = True
                break

        if skip:
            continue

        clean_sentences.append(sentence)

    return clean_sentences
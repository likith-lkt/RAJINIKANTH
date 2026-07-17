import re

# =====================================
# CLEAN ANSWER
# =====================================

def extract_answer(sentence, concept):

    answer = sentence.strip()

    # Remove extra spaces
    answer = re.sub(r'\s+', ' ', answer)

    # Remove OCR garbage
    answer = re.sub(

        r'[^a-zA-Z0-9.,()\- ]',

        '',

        answer
    )

    # Remove incomplete lines
    if len(answer.split()) < 5:

        return None

    # Limit answer size
    words = answer.split()

    if len(words) > 35:

        answer = " ".join(words[:35]) + "..."

    return answer
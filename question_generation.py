import random

# =====================================
# EASY QUESTIONS
# =====================================

easy_templates = [

    "What is {}?",

    "Define {}.",

    "Write a short note on {}.",

    "Name the uses of {}.",

    "What do you mean by {}?"
]

# =====================================
# MEDIUM QUESTIONS
# =====================================

medium_templates = [

    "Explain {} with examples.",

    "Describe the importance of {}.",

    "How is {} useful in daily life?",

    "Explain the working of {}.",

    "Describe the role of {}."
]

# =====================================
# HARD QUESTIONS
# =====================================

hard_templates = [

    "Discuss the importance of {} in detail.",

    "Explain {} with suitable examples.",

    "Analyze the role of {} in human life.",

    "Describe the advantages and disadvantages of {}.",

    "Explain the significance of {}."
]

# =====================================
# GENERATE QUESTION
# =====================================

def generate_question(sentence, concept, difficulty):

    # =================================
    # EASY
    # =================================

    if difficulty == "Easy":

        template = random.choice(

            easy_templates
        )

    # =================================
    # MEDIUM
    # =================================

    elif difficulty == "Medium":

        template = random.choice(

            medium_templates
        )

    # =================================
    # HARD
    # =================================

    else:

        template = random.choice(

            hard_templates
        )

    return template.format(concept)
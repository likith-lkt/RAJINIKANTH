import re

# =====================================
# EDUCATIONAL KEYWORDS
# =====================================

EDUCATIONAL_CONCEPTS = [

    "microorganisms",
    "bacteria",
    "fungi",
    "protozoa",
    "algae",
    "virus",
    "viruses",
    "fermentation",
    "antibiotics",
    "vaccination",
    "vaccine",
    "nitrogen fixation",
    "nitrogen cycle",
    "food preservation",
    "pasteurisation",
    "lactobacillus",
    "rhizobium",
    "pathogens",
    "communicable diseases",
    "malaria",
    "cholera",
    "tuberculosis",
    "yeast",
    "food poisoning",
    "soil fertility",
    "microbes"
]

# =====================================
# EXTRACT CONCEPTS
# =====================================

def extract_concepts(sentence):

    sentence_lower = sentence.lower()

    concepts = []

    for concept in EDUCATIONAL_CONCEPTS:

        if concept in sentence_lower:

            concepts.append(concept.title())

    return list(dict.fromkeys(concepts))[:3]
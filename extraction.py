import fitz
import re

# =====================================
# EXTRACT EDUCATIONAL TEXT
# =====================================

def extract_text(pdf_path):

    doc = fitz.open(pdf_path)

    full_text = ""

    for page in doc:

        text = page.get_text()

        # =================================
        # REMOVE PAGE NUMBERS
        # =================================

        text = re.sub(r'\b\d+\b', ' ', text)

        # =================================
        # REMOVE EXTRA SPACES
        # =================================

        text = re.sub(r'\s+', ' ', text)

        # =================================
        # REMOVE SPECIAL SYMBOLS
        # =================================

        text = re.sub(

            r'[^a-zA-Z0-9.,!?()\- ]',

            ' ',

            text
        )

        # =================================
        # ADD TO FULL TEXT
        # =================================

        full_text += text + " "

    # =====================================
    # FINAL CLEANING
    # =====================================

    full_text = re.sub(

        r'\s+',

        ' ',

        full_text
    )

    return full_text
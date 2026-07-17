# question_ranking.py

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# =====================================
# LOAD EMBEDDING MODEL
# =====================================

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

# =====================================
# QUESTION RANKING FUNCTION
# =====================================

def rank_questions(qa_pairs):

    # =====================================
    # EMPTY CHECK
    # =====================================

    if len(qa_pairs) == 0:
        return []

    # =====================================
    # EXTRACT QUESTIONS
    # =====================================

    questions = [

        item['question']

        for item in qa_pairs
    ]

    # =====================================
    # CREATE EMBEDDINGS
    # =====================================

    embeddings = model.encode(questions)

    ranked_data = []

    # =====================================
    # CALCULATE SEMANTIC SCORES
    # =====================================

    for i in range(len(questions)):

        similarity_score = np.mean(

            cosine_similarity(

                [embeddings[i]],

                embeddings

            )

        )

        ranked_data.append(

            (
                similarity_score,

                qa_pairs[i]
            )

        )

    # =====================================
    # SORT QUESTIONS
    # =====================================

    ranked_data.sort(

        key=lambda x: x[0],

        reverse=True
    )

    # =====================================
    # REMOVE DUPLICATES
    # =====================================

    final_questions = []

    seen_questions = set()

    seen_concepts = set()

    for score, item in ranked_data:

        # =================================
        # SAFE EXTRACTION
        # =================================

        question = item.get(

            'question',

            ''
        )

        concept = item.get(

            'concept',

            'general'
        )

        # =================================
        # FILTER DUPLICATES
        # =================================

        if (

            question not in seen_questions

            and concept not in seen_concepts
        ):

            final_questions.append(item)

            seen_questions.add(question)

            seen_concepts.add(concept)

    # =====================================
    # RETURN TOP QUESTIONS
    # =====================================

    return final_questions[:15]
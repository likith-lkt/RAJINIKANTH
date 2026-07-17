from flask import Flask, render_template, request, send_file
import os

from extraction import extract_text
from answer_extraction import extract_answer
from preprocessing import preprocess_text
from concept_detection import extract_concepts
from question_generation import generate_question
from question_ranking import rank_questions
from pdf_export import export_pdf

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

qa_data = []


# =====================================
# HOME PAGE
# =====================================

@app.route('/')
def home():

    return render_template('index.html')


# =====================================
# GENERATE QUESTIONS
# =====================================

@app.route('/generate', methods=['POST'])
def generate():

    global qa_data

    uploaded_file = request.files['file']

    difficulty = request.form['difficulty']

    file_path = os.path.join(

        UPLOAD_FOLDER,

        uploaded_file.filename
    )

    uploaded_file.save(file_path)

    # =====================================
    # EXTRACT TEXT
    # =====================================

    text = extract_text(file_path)

    # =====================================
    # PREPROCESS TEXT
    # =====================================

    sentences = preprocess_text(text)

    qa_pairs = []

    # =====================================
    # SELECT SENTENCES FROM ENTIRE PDF
    # =====================================

    step_size = max(1, len(sentences) // 25)

    selected_sentences = sentences[::step_size]

    # =====================================
    # TRACK USED CONCEPTS
    # =====================================

    used_concepts = set()

    # =====================================
    # GENERATE QUESTIONS
    # =====================================

    for sentence in selected_sentences:

        concepts = extract_concepts(sentence)

        if len(concepts) == 0:
            continue

        concept_count = 0

        for concept in concepts:

            concept_lower = concept.lower()

            # =================================
            # SKIP REPEATED CONCEPTS
            # =================================

            if concept_lower in used_concepts:
                continue

            # =================================
            # SKIP SHORT CONCEPTS
            # =================================

            if len(concept.split()) < 1:
                continue

            # =================================
            # GENERATE QUESTION
            # =================================

            question = generate_question(

                sentence,

                concept,

                difficulty
            )

            # =================================
            # SKIP EMPTY QUESTIONS
            # =================================

            if question is None:
                continue

            # =================================
            # REMOVE BAD QUESTIONS
            # =================================

            bad_phrases = [

                "most important",

                "which of the following",

                "what is the name",

                "how many",

                "what type",

                "what kind",

                "what was"
            ]

            bad_question = False

            for phrase in bad_phrases:

                if phrase in question.lower():

                    bad_question = True
                    break

            if bad_question:
                continue

            # =================================
            # EXTRACT ANSWER
            # =================================

            answer = extract_answer(

                sentence,

                concept
            )

            # =================================
            # SKIP BAD ANSWERS
            # =================================

            if len(answer.split()) < 5:
                continue

            # =================================
            # STORE DATA
            # =================================

            qa_pairs.append({

                "question": question,

                "answer": answer,

                "concept": concept
            })

            used_concepts.add(concept_lower)

            concept_count += 1

            # =================================
            # MAX 3 CONCEPTS PER SENTENCE
            # =================================

            if concept_count >= 3:
                break

    # =====================================
    # RANK QUESTIONS
    # =====================================

    qa_data = rank_questions(qa_pairs)

    # =====================================
    # RENDER RESULT
    # =====================================

    return render_template(

        'result.html',

        qa_data=qa_data,

        difficulty=difficulty
    )


# =====================================
# DOWNLOAD QUESTIONS ONLY
# =====================================

@app.route('/download_questions')
def download_questions():

    pdf_file = export_pdf(

        qa_data,

        "questions"
    )

    return send_file(

        pdf_file,

        as_attachment=True
    )


# =====================================
# DOWNLOAD QUESTIONS + ANSWERS
# =====================================

@app.route('/download_qa')
def download_qa():

    pdf_file = export_pdf(

        qa_data,

        "qa"
    )

    return send_file(

        pdf_file,

        as_attachment=True
    )


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == '__main__':

    app.run(debug=True)
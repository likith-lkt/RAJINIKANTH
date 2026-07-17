# pdf_export.py

from fpdf import FPDF

def export_pdf(qa_data, export_type):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    if export_type == "questions":

        pdf.cell(
            200,
            10,
            txt="QUESTION BANK",
            ln=True,
            align='C'
        )

        pdf.ln(10)

        for i, item in enumerate(qa_data, start=1):

            pdf.multi_cell(
                0,
                10,
                txt=f"Q{i}. {item['question']}"
            )

            pdf.ln(5)

        file_name = "questions_only.pdf"

    else:

        pdf.cell(
            200,
            10,
            txt="QUESTION AND ANSWER BANK",
            ln=True,
            align='C'
        )

        pdf.ln(10)

        for i, item in enumerate(qa_data, start=1):

            pdf.multi_cell(
                0,
                10,
                txt=f"Q{i}. {item['question']}"
            )

            pdf.multi_cell(
                0,
                10,
                txt=f"Answer: {item['answer']}"
            )

            pdf.ln(5)

        file_name = "questions_answers.pdf"

    pdf.output(file_name)

    return file_name
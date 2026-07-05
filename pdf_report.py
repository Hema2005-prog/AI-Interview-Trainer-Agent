from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


def generate_pdf(
    filename,
    questions,
    answers,
    evaluation
):

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>AI Interview Report</b>", styles["Title"])
    )

    elements.append(
        Paragraph("<br/>", styles["Normal"])
    )

    elements.append(
        Paragraph("<b>Interview Questions</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(questions.replace("\n", "<br/>"), styles["Normal"])
    )

    elements.append(
        Paragraph("<br/>", styles["Normal"])
    )

    elements.append(
        Paragraph("<b>Candidate Answers</b>", styles["Heading2"])
    )

    for i, answer in enumerate(answers, start=1):

        elements.append(
            Paragraph(
                f"<b>Answer {i}</b><br/>{answer}",
                styles["Normal"]
            )
        )

    elements.append(
        Paragraph("<br/>", styles["Normal"])
    )

    elements.append(
        Paragraph("<b>AI Evaluation</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            evaluation.replace("\n", "<br/>"),
            styles["Normal"]
        )
    )

    pdf.build(elements)
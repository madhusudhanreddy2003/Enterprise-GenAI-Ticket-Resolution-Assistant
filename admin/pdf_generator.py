from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(ticket, filepath):

    doc = SimpleDocTemplate(filepath)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Enterprise Ticket Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"<b>Ticket No:</b> #{ticket[0]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Issue:</b> {ticket[1]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Category:</b> {ticket[2]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Priority:</b> {ticket[3]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Status:</b> {ticket[6]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Created At:</b> {ticket[7]}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Resolved At:</b> {ticket[8] if ticket[8] else 'Not Resolved'}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "<b>Resolution</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            str(ticket[4]).replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "<b>Summary</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            str(ticket[5]).replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )

    doc.build(content)
import os
from werkzeug.utils import secure_filename

from flask import Flask, render_template, request, redirect, url_for

from admin.ticket_details import get_ticket

from flask import send_file

from admin.pdf_generator import create_pdf

from rag.rag_engine import get_resolution

from utils.ticket_manager import (
    generate_ticket_number,
    save_ticket,
    mark_resolved,
    mark_pending,
    escalate_ticket
)

from utils.classifier import classify_ticket


from admin.dashboard import (
    get_stats,
    get_all_tickets
)

app = Flask(__name__)


@app.route("/resolve/<ticket_no>")
def resolve(ticket_no):

    mark_resolved(ticket_no)

    return render_template(
        "status.html",
        message=f"✅ Ticket #{ticket_no} has been resolved successfully."
    )


@app.route("/pending/<ticket_no>")
def pending(ticket_no):

    mark_pending(ticket_no)

    return render_template(
        "status.html",
        message=f"🔄 Ticket #{ticket_no} has been marked as pending."
    )


@app.route("/escalate/<ticket_no>")
def escalate(ticket_no):

    escalate_ticket(ticket_no)

    return render_template(
        "status.html",
        message=f"⚠️ Ticket #{ticket_no} has been escalated."
    )


@app.route("/", methods=["GET", "POST"])
def chat():

    response = ""
    ticket_no = ""

    if request.method == "POST":

        user_query = request.form["query"]

        ticket_no = generate_ticket_number()

        # Generate AI response FIRST
        response = get_resolution(user_query)

        category, priority = classify_ticket(
            user_query
        )

        resolution = response

        summary = (
            f"{category} issue reported. "
            f"AI generated SOP-based resolution."
        )

        save_ticket(
            ticket_no,
            user_query,
            category,
            priority,
            resolution,
            summary
        )

    return render_template(
        "chat.html",
        response=response,
        ticket_no=ticket_no
    )


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if (
            username == "admin"
            and
            password == "admin@123"
        ):
            return redirect(url_for("dashboard"))

    return render_template("admin_login.html")


@app.route("/admin/dashboard")
def dashboard():

    stats = get_stats()

    tickets = get_all_tickets()

    return render_template(
        "dashboard.html",
        stats=stats,
        tickets=tickets
    )


@app.route("/ticket/<ticket_no>")
def ticket_details(ticket_no):

    ticket = get_ticket(ticket_no)

    return render_template(
        "ticket_details.html",
        ticket=ticket
    )

@app.route("/pdf/<ticket_no>")
def download_pdf(ticket_no):

    ticket = get_ticket(ticket_no)

    filename = f"downloads/{ticket_no}.pdf"

    create_pdf(
        ticket,
        filename
    )

    return send_file(
        filename,
        as_attachment=True
    )

@app.route("/admin/upload_sop", methods=["GET", "POST"])
def upload_sop():

    if request.method == "POST":

        file = request.files["sop_file"]

        filename = secure_filename(file.filename)

        file.save(
            os.path.join(
                "sop_docs",
                filename
            )
        )

        return "SOP Uploaded Successfully"

    return render_template(
        "upload_sop.html"
    )

@app.route("/admin/upload_csv", methods=["GET", "POST"])
def upload_csv():

    if request.method == "POST":

        file = request.files["csv_file"]

        filename = secure_filename(
            file.filename
        )

        path = os.path.join(
            "historical_data",
            filename
        )

        file.save(path)

        return """
        CSV Uploaded Successfully

        Run:
        python rag/ingest_tickets.py
        """

    return render_template(
        "upload_csv.html"
    )


if __name__ == "__main__":
    app.run(debug=True)
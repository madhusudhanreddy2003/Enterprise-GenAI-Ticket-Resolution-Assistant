import sqlite3


def generate_ticket_number():

    conn = sqlite3.connect("database/tickets.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tickets")

    count = cursor.fetchone()[0]

    conn.close()

    return f"{count+1:03d}"


def save_ticket(
    ticket_no,
    issue,
    category,
    priority,
    resolution,
    summary
):

    conn = sqlite3.connect("database/tickets.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tickets
        (
            ticket_no,
            issue,
            category,
            priority,
            resolution,
            summary,
            status
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            ticket_no,
            issue,
            category,
            priority,
            resolution,
            summary,
            "Pending"
        )
    )

    conn.commit()

    conn.close()

def update_ticket(ticket_no,
                  category,
                  priority,
                  resolution,
                  summary):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET
            category=?,
            priority=?,
            resolution=?,
            summary=?
        WHERE ticket_no=?
    """,
    (
        category,
        priority,
        resolution,
        summary,
        ticket_no
    ))

    conn.commit()
    conn.close()


def update_status(ticket_no, status):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status=?
        WHERE ticket_no=?
    """,
    (
        status,
        ticket_no
    ))

    conn.commit()
    conn.close()


def get_ticket(ticket_no):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tickets
        WHERE ticket_no=?
    """,
    (ticket_no,))

    ticket = cursor.fetchone()

    conn.close()

    return ticket


def get_all_tickets():

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tickets
        ORDER BY id DESC
    """)

    tickets = cursor.fetchall()

    conn.close()

    return tickets

def mark_resolved(ticket_no):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET
            status='Resolved',
            resolved_at=CURRENT_TIMESTAMP
        WHERE ticket_no=?
    """, (ticket_no,))

    conn.commit()
    conn.close()

def mark_pending(ticket_no):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status='Pending'
        WHERE ticket_no=?
    """, (ticket_no,))

    conn.commit()
    conn.close()

def escalate_ticket(ticket_no):

    conn = sqlite3.connect("database/tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status='Escalated'
        WHERE ticket_no=?
    """, (ticket_no,))

    conn.commit()
    conn.close()
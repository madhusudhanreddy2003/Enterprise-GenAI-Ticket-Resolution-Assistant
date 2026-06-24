import sqlite3

DB_PATH = "database/tickets.db"

def get_stats():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tickets")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status='Resolved'"
    )
    resolved = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status='Pending'"
    )
    pending = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status='Escalated'"
    )
    escalated = cursor.fetchone()[0]

    conn.close()

    return {
        "total": total,
        "resolved": resolved,
        "pending": pending,
        "escalated": escalated
    }


def get_all_tickets():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
        ticket_no,
        issue,
        status,
        created_at
        FROM tickets
        ORDER BY id DESC
    """)

    tickets = cursor.fetchall()

    conn.close()

    return tickets
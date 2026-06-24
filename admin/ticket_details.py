import sqlite3

DB_PATH = "database/tickets.db"

def get_ticket(ticket_no):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            ticket_no,
            issue,
            category,
            priority,
            resolution,
            summary,
            status,
            created_at,
            resolved_at
        FROM tickets
        WHERE ticket_no = ?
    """, (ticket_no,))

    ticket = cursor.fetchone()

    conn.close()

    return ticket
from database import get_db

def get_events():
    db = get_db()
    db.row_factory = None

    events = db.execute("SELECT * FROM events").fetchall()

    return events



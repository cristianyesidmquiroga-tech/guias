from models import db


def guardar(objeto):
    try:
        db.session.add(objeto)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise

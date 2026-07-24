import tempfile
from flask_session import Session
from datetime import timedelta

def init_session(app):
    app.config.update(
        SESSION_TYPE='filesystem',
        SESSION_FILE_DIR=tempfile.gettempdir(),
        SESSION_FILE_THRESHOLD=5000,
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
        SESSION_USE_SIGNER=True,
        SESSION_COMPRESS=True
    )
    Session(app)

def check_session_size(session):
    """Check if session size is approaching limit"""
    import sys
    import pickle
    session_size = sys.getsizeof(pickle.dumps(dict(session)))
    if session_size > 3000:  # Warning at 3KB
        return False
    return True

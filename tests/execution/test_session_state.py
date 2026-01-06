from app.context.session_state import SessionState


def test_session_state_tracks_last_app():
    session = SessionState()
    assert session.get_last_app() is None

    session.set_last_app("notepad")
    assert session.get_last_app() == "notepad"

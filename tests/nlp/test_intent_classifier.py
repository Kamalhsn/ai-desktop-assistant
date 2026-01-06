from app.nlp.intent_classifier import classify_intent
from app.config.constants import (
    INTENT_OPEN_APP,
    INTENT_OPEN_LAST,
    INTENT_CLOSE_LAST,
    INTENT_EXIT,
    INTENT_UNKNOWN,
)


def test_open_application():
    intent = classify_intent("open notepad")
    assert intent.name == INTENT_OPEN_APP
    assert intent.parameters["app_name"] == "notepad"


def test_open_last_application():
    intent = classify_intent("open it again")
    assert intent.name == INTENT_OPEN_LAST


def test_close_last_application():
    intent = classify_intent("close it")
    assert intent.name == INTENT_CLOSE_LAST


def test_exit_intent():
    intent = classify_intent("exit")
    assert intent.name == INTENT_EXIT


def test_unknown_intent():
    intent = classify_intent("random gibberish")
    assert intent.name == INTENT_UNKNOWN

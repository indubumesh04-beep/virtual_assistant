import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from nlp import get_intent

def test_get_intent_email():
    res = get_intent("I want to send an email")
    assert res['intent'] == 'send_email'

def test_get_intent_reminder():
    res = get_intent("remind me to buy milk")
    assert res['intent'] == 'set_reminder'

def test_get_intent_search():
    res = get_intent("what is python")
    assert res['intent'] == 'search'
    assert res['parameters']['query'] == 'what is python'

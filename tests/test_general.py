import os
import re
import pytest
import collections

from tf.fabric import Fabric

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TF_FOLDER = 'tf'
latest_data_folder = sorted(os.listdir(os.path.join(ROOT_DIR, TF_FOLDER)), key=lambda v: tuple(int(p) for p in v.split('.')))[-1]

TF = Fabric(locations=os.path.join(ROOT_DIR, TF_FOLDER, latest_data_folder))

api = TF.load('''
    otype abc_order bol_gloss bol_lexeme_dict book case chapter degree freq_lemma gloss gn lex lex_utf8 mood morphology nu orig_order ps sp strongs subverse tense translit_SBL verse voice word
''')
api.loadLog()
api.makeAvailableIn(globals())

F, L, T = api.F, api.L, api.T

def test_example():
    assert 1 + 1 == 2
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

def test_type_of_values_from_features():
    for word in F.otype.s('word'):
        abc_order = F.abc_order.v(word)
        chapter = F.chapter.v(word)
        freq_lemma = F.freq_lemma.v(word)
        num = F.num.v(word)
        strong = F.strong.v(word)
        verse = F.verse.v(word)

        assert type(abc_order) == int
        assert type(chapter) == int
        assert type(freq_lemma) == int
        assert type(num) == int
        assert type(strong) == int
        assert type(verse) == int
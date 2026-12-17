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

def test_sections_and_words_present(tf_api):
    words = F.otype.s("word")
    books = F.otype.s("book")
    chapters = F.otype.s("chapter")
    verses = F.otype.s("verse")

    assert len(words) > 0
    assert len(books) > 0
    assert len(chapters) >= len(books)
    assert len(verses) >= len(chapters)


def test_verse_slots_are_contiguous_and_ordered(tf_api):
    prev_end = 0
    for v in F.otype.s("verse"):
        slots = L.d(v, otype="word")
        assert len(slots) >= 1
        assert slots[0] == prev_end + 1
        assert slots == tuple(range(slots[0], slots[-1] + 1))
        prev_end = slots[-1]
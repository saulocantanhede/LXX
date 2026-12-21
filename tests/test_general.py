import os
import re
import pytest
import collections

from tf.fabric import Fabric

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TF_BASE_DIR = os.path.join(ROOT_DIR, 'tf')

def version_sort_key(name: str):
    parts = tuple(int(p) for p in name.split('.') if p.isdigit())
    # Rank dotted semver folders (e.g. 0.0.5) above legacy year folders (e.g. 1935)
    is_semver = 1 if '.' in name else 0
    return (is_semver, parts)


def get_latest_tf_dir(base_dir: str) -> str:
    candidates = [
        entry
        for entry in os.listdir(base_dir)
        if os.path.isdir(os.path.join(base_dir, entry)) and not entry.startswith('.')
    ]
    if not candidates:
        raise FileNotFoundError(f'No TF version directories found in {base_dir}')
    return sorted(candidates, key=version_sort_key)[-1]

latest_data_folder = get_latest_tf_dir(TF_BASE_DIR)
TF = Fabric(locations=os.path.join(TF_BASE_DIR, latest_data_folder))

features = '''
otype abc_order bol_gloss bol_lexeme_dict book book_english book_short case chapter degree freq_lemma gender gloss lemma mood morph num number person sp strong subverse tense text translit translit_SBL type unaccent verse voice
'''

api = TF.load(features)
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

        if abc_order: assert type(abc_order) == int
        if chapter: assert type(chapter) == int
        if freq_lemma: assert type(freq_lemma) == int
        if num: assert type(num) == int
        if strong: assert type(strong) == int
        if verse: assert type(verse) == int
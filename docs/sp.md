Doc4TF pages for LXX (version 0.0.5)
# Feature: sp
Data type|Feature type|Available for nodes
---|---|---
[`String`](featuresbydatatype.md#string)|[`Node`](featuresbytype.md#node)| [`word`](featuresbynodetype.md#word) 
## Description
part of speech

## Notes

The classification of part of speech follows the nomenclature used in the [`BHSA`](https://etcbc.github.io/bhsa/features/sp/) and [`N1904`](https://centerblc.github.io/N1904/features/sp.html) from the morphological tag in the dataset ([`morph`](morph.md#readme) feature).

The value `indn` stands for the classification `indeclinable number`.

Some words were classified according to the part of speech of their lemma according to what is used in the N1904 dataset. The correspondence adopted in this dataset is shown in the below table:

Lemma | Part of Speech
---|---
ὁ | art
αὐτός | pron
τίς | pron
ὅς | pron
οὗτος | pron
ἄλλος | adjv
ἐκεῖνος | pron
ἑαυτοῦ | pron
σεαυτοῦ | pron
ἐμαυτοῦ | pron
τοσοῦτος | pron
τοιοῦτος | pron
ἀλλήλων | pron
ὅδε | pron
τηλικοῦτος | pron
τοιόσδε | pron
τοῦτο | pron
σύ | pron
ἐγώ | pron
οὐδείς | adjv
σός | adjv
ὅσος | pron
ὑμῖν | pron
μου | pron
ὑμῶν | pron
σοῦ | pron
σοί | pron
ἐμοῦ | pron
μοι | pron
μέ | pron
σέ | pron
ἡμῶν | pron
ἐμοί | pron
ἡμᾶς | pron
ὑμεῖς | pron
ὑμᾶς | pron
ἡμεῖς | pron
ἐμέ | pron
ἡμῖν | pron
οὗ | advb
οἷος | pron
καθά | conj
μέθη | subs
ὅσπερ | pron
ὁστισοῦν | pron
μηδείς | adjv
πηλίκος | adjv
τις | pron
ἀληθής | adjv
δέ | conj
οὖν | conj
ἤ | conj
γάρ | conj
ἐπάν | conj
ἄν | intj
μέν | conj
ὡσεί | conj
εἰ | conj
ποτέ | advb
ἐάν | conj
οὐδέ | conj
ναί | intj
ὅπου | advb
πῶς | advb
ἄρα | conj
ὥστε | conj
δή | intj
πότε | advb
ἆρα | conj
μήν | subs
γέ | intj
τοίνυν | conj
μέντοι | conj
νή | intj
τοιγαροῦν | conj
τε | conj
ὥς | conj
ἦ | conj
μήποτε | advb
γοῦν | conj
τοι | advb
μά | advb
μέντοιγε | advb

## Feature Values
### Frequency for nodetype [word](featuresbynodetype.md#word)
Value|Occurences
---|---
subs|166080
verb|101899
art|88443
conj|81738
pron|69579
prep|54908
adjv|33768
advb|21179
indn|3553
intj|2546

Total frequency of feature: 623693.
  

Created on Dec. 20, 2026 using [Doc4TF version 0.5.2 (July 10, 2024)](https://github.com/tonyjurg/Doc4TF/blob/main/CreateFeatureDoc.ipynb) 
Doc4TF pages for LXX (version 0.0.5)
# Feature: morph
Data type|Feature type|Available for nodes
---|---|---
[`String`](featuresbydatatype.md#string)|[`Node`](featuresbytype.md#node)| [`word`](featuresbynodetype.md#word) 
## Description
morphological tag

## Notes

The `morph` feature contains the raw morphological tag assigned to each word according to Packard's Morphological Analysis. It helps in the identification of the morphological properties of words, such as their part of speech, tense, mood, voice, case, gender, and number.

Each tag consists of two parts:
1. TYPE (up to 3 columns): identifies the part of speech and its inflectional/stem subclass.
2. PARSE (up to 6 columns): encodes the grammatical parsing of the specific word form.

### TYPE Codes (part of speech and subclass)

Up to 3 columns are used to identify the part of speech and its declension, pronoun, or verb stem class.

 Code | Description 
 --- | --- 
 `A` | Adjective 
 `C` | Conjunction 
 `D` | Adverb 
 `I` | Interjection 
 `M` | Indeclinable number 
 `N` | Noun 
 `P` | Preposition 
 `R` | Pronoun 
 `V` | Verb 
 `X` | Particle 

### PARSE Codes (grammatical form)

Up to 6 columns are used to parse each inflected form.

#### Nouns and Pronouns (3 columns)

 Column | Category | Values 
 --- | --- | --- 
 Col. 1 | Case | `N` (nominative), `G` (genitive), `D` (dative), `A` (accusative), `V` (vocative) 
 Col. 2 | Number | `S` (singular), `D` (dual), `P` (plural) 
 Col. 3 | Gender | `M` (masculine), `F` (feminine), `N` (neuter) 

#### Adjectives (up to 4 columns)

* Cols. 1–3: Same as nouns & pronouns (case, number, gender).
* Col. 4: Degree (only when irregular): `C` (comparative), `S` (superlative).

#### Verbs (up to 5 columns; 6 columns for participles)

 Column | Category | Values 
 --- | --- | --- 
 Col. 1 | Tense | `P` (present), `I` (imperfect), `F` (future), `A` (aorist), `X` (perfect), `Y` (pluperfect) 
 Col. 2 | Voice | `A` (active), `M` (middle), `P` (passive) 
 Col. 3 | Mood | `I` (indicative), `D` (imperative), `S` (subjunctive), `O` (Optative), `N` (infinitive), `P` (participle) 
 Col. 4 | Person | `1`, `2`, `3` *(finite verbs only)* 
 Col. 5 | Number | `S` (singular), `D` (dual), `P` (plural) *(finite verbs only)* 
 Cols. 4–6 | Participle parsing | Same as nouns cols. 1–3: case, number, gender *(participles only)* 

For detailed information on how to decode the feature values, see [`https://ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/*Morph-Coding`](https://ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/*Morph-Coding).

## Feature Values
### Frequency for nodetype [word](featuresbynodetype.md#word)
Value|Occurences
---|---
C|74149
P|54907
N-NSM|23672
D|21103
N-GSM|20313
V-AAI3S|16660
N-ASF|14179
N-ASM|13719
N-GSF|12483
RP-GS|11506

Total frequency of feature: 623693. Note: table truncated.
  

Created on Dec. 20, 2026 using [Doc4TF version 0.5.2 (July 10, 2024)](https://github.com/tonyjurg/Doc4TF/blob/main/CreateFeatureDoc.ipynb) 
Doc4TF pages for LXX (version 0.0.5)
# Overview features by node type
Overview by [name](featuresbyname.md), [data type](featuresbydatatype.md), or [feature type](featuresbytype.md).
## book

Feature|Feature type|Data type|Description|Examples
---|---|---|---|---
[`book`](book.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (full name)|`Abdias` `Aggaeus` `Amos` `Baruch`
[`book_english`](book_english.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name in English|`Amos` `Baruch` `Bel_and_the_Dragon_OG` `Bel_and_the_Dragon_Th`
[`book_short`](book_short.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (abbreviated)|`1CH` `1ES` `1KI` `1MA`
## chapter

Feature|Feature type|Data type|Description|Examples
---|---|---|---|---
[`book`](book.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (full name)|`Abdias` `Aggaeus` `Amos` `Baruch`
[`book_english`](book_english.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name in English|`Amos` `Baruch` `Bel_and_the_Dragon_OG` `Bel_and_the_Dragon_Th`
[`book_short`](book_short.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (abbreviated)|`1CH` `1ES` `1KI` `1MA`
[`chapter`](chapter.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|chapter|`1` `2` `3` `4`
## verse

Feature|Feature type|Data type|Description|Examples
---|---|---|---|---
[`book`](book.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (full name)|`Abdias` `Aggaeus` `Amos` `Baruch`
[`book_english`](book_english.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name in English|`Amos` `Baruch` `Bel_and_the_Dragon_OG` `Bel_and_the_Dragon_Th`
[`book_short`](book_short.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (abbreviated)|`1CH` `1ES` `1KI` `1MA`
[`chapter`](chapter.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|chapter|`1` `2` `3` `4`
[`verse`](verse.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|verse|`2` `3` `1` `4`
## subverse

Feature|Feature type|Data type|Description|Examples
---|---|---|---|---
[`subverse`](subverse.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|subverse|`a` `b` `c` `d`
## word

Feature|Feature type|Data type|Description|Examples
---|---|---|---|---
[`abc_order`](abc_order.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|dictionary order|`9434` `7030` `2164` `4638`
[`bol_gloss`](bol_gloss.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|BOL English gloss|`the` `and, even, also, namely` `he, she, it, they, them, same` `in, on, among`
[`bol_lexeme_dict`](bol_lexeme_dict.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|BOL dictionary form of lemma|`ὁ, ἡ, τό` `καί` `αὐτός, -ή, -ό` `ἐν`
[`book`](book.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (full name)|`Abdias` `Aggaeus` `Amos` `Baruch`
[`book_english`](book_english.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name in English|`Amos` `Baruch` `Bel_and_the_Dragon_OG` `Bel_and_the_Dragon_Th`
[`book_short`](book_short.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|book name (abbreviated)|`1CH` `1ES` `1KI` `1MA`
[`case`](case.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|grammatical case|`accusative` `genitive` `nominative` `dative`
[`chapter`](chapter.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|chapter|`1` `2` `3` `4`
[`degree`](degree.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|grammatical degree|`superlative` `comparative`
[`freq_lemma`](freq_lemma.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|frequency of word in corpus|`88444` `62231` `29396` `14316`
[`gender`](gender.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|grammatical gender|`masculine` `feminine` `neuter`
[`gloss`](gloss.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|gloss|`the` `and; even` `he; him` `in`
[`lemma`](lemma.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|lexical lemma|`ὁ` `καί` `αὐτός` `ἐν`
[`mood`](mood.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|verbal mood|`indicative` `participle` `infinitive` `imperative`
[`morph`](morph.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|morphological tag|`C` `P` `N-NSM` `D`
[`num`](num.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|sequence word number|`1` `2` `3` `4`
[`number`](number.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|grammatical number|`singular` `plural` `dual`
[`person`](person.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|grammatical person|`p3` `p2` `p1`
[`sp`](sp.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|part of speech|`subs` `verb` `art` `conj`
[`strong`](strong.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|Strong number|`3588` `2532` `846` `1722`
[`tense`](tense.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|verbal tense|`aorist` `present` `future` `perfect`
[`text`](text.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|the text of the word as it appears in the surface text|`καὶ` `ἐν` `τοῦ` `αὐτοῦ`
[`translit`](translit.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|No feature description|`o` `kai` `autos` `en`
[`translit_SBL`](translit_SBL.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|SBL transliteration|`kai` `en` `tou` `autou`
[`type`](type.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|morphological type|`demonstrative` `personal/possessive` `relative` `interrogative/indefinite`
[`unaccent`](unaccent.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|No feature description|`ο` `και` `αυτος` `εν`
[`verse`](verse.md#readme)|[`Node`](featuresbytype.md#Node)|[`Integer`](featuresbydatatype.md#Integer)|verse|`2` `3` `1` `4`
[`voice`](voice.md#readme)|[`Node`](featuresbytype.md#Node)|[`String`](featuresbydatatype.md#String)|verbal voice|`active` `middle` `passive`


Created on Dec. 20, 2026 using [Doc4TF version 0.5.2 (July 10, 2024)](https://github.com/tonyjurg/Doc4TF/blob/main/CreateFeatureDoc.ipynb)
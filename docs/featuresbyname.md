Doc4TF pages for LXX (version 0.0.5)
# Overview features by name (alphabetical)
Overview by [node type](featuresbynodetype.md), [feature type](featuresbytype.md), or [data type](featuresbydatatype.md).

Feature|Feature type|Data type|Available on nodes|Description|Examples
---|---|---|---|---|---
[`abc_order`](abc_order.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`word`](featuresbynodetype.md#word) |dictionary order|`9434` `7030` `2164` `4638`
[`bol_gloss`](bol_gloss.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |BOL English gloss|`the` `and, even, also, namely` `he, she, it, they, them, same`
[`bol_lexeme_dict`](bol_lexeme_dict.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |BOL dictionary form of lemma| `ὁ, ἡ, τό` `καί` `αὐτός, -ή, -ό`
[`book`](book.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`book`](featuresbynodetype.md#book) [`chapter`](featuresbynodetype.md#chapter) [`verse`](featuresbynodetype.md#verse) [`word`](featuresbynodetype.md#word) |book name (full name)|`Abdias` `Aggaeus` `Amos` `Baruch`
[`book_english`](book_english.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`book`](featuresbynodetype.md#book) [`chapter`](featuresbynodetype.md#chapter) [`verse`](featuresbynodetype.md#verse) [`word`](featuresbynodetype.md#word) |book name in English|`Amos` `Baruch` `Bel_and_the_Dragon_OG` `Bel_and_the_Dragon_Th`
[`book_short`](book_short.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`book`](featuresbynodetype.md#book) [`chapter`](featuresbynodetype.md#chapter) [`verse`](featuresbynodetype.md#verse) [`word`](featuresbynodetype.md#word) |book name (abbreviated)|`1CH` `1ES` `1KI` `1MA`
[`case`](case.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |grammatical case|`accusative` `genitive` `nominative` `dative`
[`chapter`](chapter.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`chapter`](featuresbynodetype.md#chapter) [`verse`](featuresbynodetype.md#verse) [`word`](featuresbynodetype.md#word) |chapter|`1` `2` `3` `4`
[`degree`](degree.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |grammatical degree|`superlative` `comparative`
[`freq_lemma`](freq_lemma.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`word`](featuresbynodetype.md#word) |frequency of word in corpus|`88444` `62231` `29396` `14316`
[`gender`](gender.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |grammatical gender|`masculine` `feminine` `neuter`
[`gloss`](gloss.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |gloss|`the` `and; even` `he; him` `in`
[`lemma`](lemma.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |lexical lemma|`ὁ` `καί` `αὐτός` `ἐν`
[`mood`](mood.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |verbal mood|`indicative` `participle` `infinitive` `imperative`
[`morph`](morph.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |morphological tag|`C` `P` `N-NSM` `D`
[`num`](num.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`word`](featuresbynodetype.md#word) |sequence word number|`1` `2` `3` `4`
[`number`](number.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |grammatical number|`singular` `plural` `dual`
[`oslots`](oslots.md#readme)|[`Edge`](featuresbytype.md#edge)|[`String`](featuresbydatatype.md#string)||No feature description|No values
[`otype`](otype.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)||No feature description|No values
[`person`](person.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |grammatical person|`p3` `p2` `p1`
[`sp`](sp.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |part of speech|`subs` `verb` `art` `conj`
[`strong`](strong.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`word`](featuresbynodetype.md#word) |Strong number|`3588` `2532` `846` `1722`
[`subverse`](subverse.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`subverse`](featuresbynodetype.md#subverse) |subverse|`a` `b` `c` `d`
[`tense`](tense.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |verbal tense|`aorist` `present` `future` `perfect`
[`text`](text.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |the text of the word as it appears in the surface text|`καὶ` `ἐν` `τοῦ` `αὐτοῦ`
[`translit`](translit.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |No feature description|`o` `kai` `autos` `en`
[`translit_SBL`](translit_SBL.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |SBL transliteration|`kai` `en` `tou` `autou`
[`type`](type.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |morphological type|`demonstrative` `personal/possessive` `relative` `interrogative/indefinite`
[`unaccent`](unaccent.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |No feature description|`ο` `και` `αυτος` `εν`
[`verse`](verse.md#readme)|[`Node`](featuresbytype.md#node)|[`Integer`](featuresbydatatype.md#integer)|[`verse`](featuresbynodetype.md#verse) [`word`](featuresbynodetype.md#word) |verse|`2` `3` `1` `4`
[`voice`](voice.md#readme)|[`Node`](featuresbytype.md#node)|[`String`](featuresbydatatype.md#string)|[`word`](featuresbynodetype.md#word) |verbal voice|`active` `middle` `passive`


Created on Dec. 18, 2026 using [Doc4TF version 0.5.2 (July 10, 2024)](https://github.com/tonyjurg/Doc4TF/blob/main/CreateFeatureDoc.ipynb)
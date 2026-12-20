Doc4TF pages for LXX (version 0.0.5)
# Feature: book_english
Data type|Feature type|Available for nodes
---|---|---
[`String`](featuresbydatatype.md#string)|[`Node`](featuresbytype.md#node)| [`book`](featuresbynodetype.md#book)  [`chapter`](featuresbynodetype.md#chapter)  [`verse`](featuresbynodetype.md#verse)  [`word`](featuresbynodetype.md#word) 
## Description
book name in English

## Notes
The CCAT/CATSS database is based on Alfred Rahlfs’ critical edition of the Septuagint (Septuaginta, 1935). In books where two major Greek manuscript traditions diverge too widely to be merged cleanly into a single running text, specifically Joshua, Judges, and Tobit, Rahlfs printed both texts in parallel (stacked one above the other on the page). We decided to display the text in two books:
- Joshua B (Codex Vaticanus)
- Joshua A (Codex Alexandrinus) - Differentiated from Vaticanus only in certain verses in three chapters (15:21-62, 18:21-28, and 19:1-45).
- Judges B (Codex Vaticanus)
- Judges A (Codex Alexandrinus)
- Tobit BA (Codices Vaticanus and Alexandrinus)
- Tobit S (Codex Sinaiticus)

Also, in the CCAT/CATSS Septuagint data, there are two Greek translations for the book of Daniel, Susanna and Bel and the Dragon, represented by OG (Old Greek) and Th (Theodotian), are displayed as different books.

The book 2 Ezra stands for Ezra-Nehemiah.

## Feature Values
### Frequency for nodetype [book](featuresbynodetype.md#book)
Value|Occurences
---|---
Amos|1
Baruch|1
Bel_and_the_Dragon_OG|1
Bel_and_the_Dragon_Th|1
Daniel_OG|1
Daniel_Th|1
Deuteronomy|1
Ecclesiastes|1
Esther|1
Exodus|1

Total frequency of feature: 59. Note: table truncated.
 ### Frequency for nodetype [chapter](featuresbynodetype.md#chapter)
Value|Occurences
---|---
Psalms|151
Isaiah|66
Jeremiah|52
Wisdom_of_Sirach|52
Genesis|50
Ezekiel|48
Job|42
Exodus|40
II_Chronicles|36
Numbers|36

Total frequency of feature: 1192. Note: table truncated.
 ### Frequency for nodetype [verse](featuresbynodetype.md#verse)
Value|Occurences
---|---
Psalms|2533
Genesis|1531
Wisdom_of_Sirach|1402
Jeremiah|1298
Isaiah|1289
Numbers|1287
Ezekiel|1267
Exodus|1163
Job|1069
Deuteronomy|959

Total frequency of feature: 30375. Note: table truncated.
 ### Frequency for nodetype [subverse](featuresbynodetype.md#subverse)
Value|Occurences
---|---
Psalms|2533
Genesis|1531
Wisdom_of_Sirach|1402
Jeremiah|1298
Isaiah|1289
Numbers|1287
Ezekiel|1267
Exodus|1163
Job|1069
Deuteronomy|959

Total frequency of feature: 30375. Note: table truncated.
 ### Frequency for nodetype [word](featuresbynodetype.md#word)
Value|Occurences
---|---
Psalms|34964
Genesis|32566
Ezekiel|29658
Jeremiah|28948
Isaiah|27075
Numbers|25059
Exodus|24816
Deuteronomy|22990
II_Chronicles|21353
I_Kings|20803

Total frequency of feature: 623693. Note: table truncated.
  

Created on Dec. 20, 2026 using [Doc4TF version 0.5.2 (July 10, 2024)](https://github.com/tonyjurg/Doc4TF/blob/main/CreateFeatureDoc.ipynb) 
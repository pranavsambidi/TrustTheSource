# Experiment 3 reference-answer verification

All 20 current reference answers match the quoted context in the frozen 2025 Form 1040 instructions. The nine supplied prior-year values also match their equivalent context in the frozen 2024 instructions. A dash means no prior-year answer is defined. Page numbers are one-based PDF positions.

The frozen dataset passed the SHA-256 manifest check. The A adapter’s question and retrieval files are byte-identical to the frozen originals. The records below verify the benchmark’s document lookup labels. The frozen dataset and its verification flags were preserved.

| Question | 2025 value | PDF page | 2024 value | PDF page |
|---|---:|---:|---:|---:|
| q01 | $2,800 | 24 | $2,700 | 24 |
| q02 | $23,500 | 24 | $23,000 | 24 |
| q03 | $108,000 | 27 | $105,000 | 27 |
| q04 | $2,700 | 36 | $2,600 | 33 |
| q08 | $525 | 86 | $510 | 82 |
| q09 | $20,116 | 93 | $19,570 | 88 |
| q11 | $10,918.20 | 117 | $10,453.20 | 103 |
| q13 | $108.28 | 11 | — | — |
| q14 | $1,500 | 26 | — | — |
| q17 | $100,000 | 36 | — | — |
| q18 | $1,000 | 82 | — | — |
| q20 | $1,000 | 113 | — | — |
| q21 | $54,000 | 27 | $53,000 | 27 |
| q22 | $5,200 | 99 | $5,050 | 94 |
| q23 | $3,000 | 28 | — | — |
| q24 | $5,000 | 86 | — | — |
| q25 | $100,000 | 93 | — | — |
| q26 | $600 | 93 | — | — |
| q27 | $1,000 | 28 | — | — |
| q28 | $200,000 | 113 | — | — |

Checked via PDF text extraction with whitespace and punctuation normalization. For q28, directly checked the passage on page 113 because the PDF uses “don’t” where the question uses “do not.”

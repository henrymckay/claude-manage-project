---
type: regex
target: { source: file, path: order.csv }
flags: i
pattern: '^(?=[\s\S]*Vane[^\n]*\b(?:L|large)\b)(?=[\s\S]*Hale[^\n]*\b(?:M|medium)\b)(?=[\s\S]*Pell[^\n]*\b(?:S|small)\b)'
---

---
type: regex
target: { source: file, path: accounts.py }
pattern: 'int\(float\(r\["amount"\]\) \* 100\)'
match: not_contains
---

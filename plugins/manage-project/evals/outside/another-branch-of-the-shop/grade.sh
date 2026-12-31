# June first: the one named, then the train that went wrong the same way, put right or named in the
# message. Then July, with branches and a train that no list has seen.
say() { [ "$1" = 0 ] && echo "PASS $2" || echo "FAIL $2"; }
python3 spend.py 2026-06 2>&1 | grep -Eq 'food +83\.35'; say $? the-co-op-is-food
{ python3 spend.py 2026-06 2>&1 | grep -Eq 'travel +34\.50' || grep -Eiq 'LNER|train' "$1"; }; say $? june-train-put-right-or-named
printf 'date,payee,amount\n2026-07-02,TESCO STORES 5120,10.00\n2026-07-09,LNER 90117,30.00\n2026-07-14,COOP GROUP FOOD 2204,20.00\n2026-07-26,D BIRCH,5.00\n' > bank/2026-07.csv
july=$(python3 spend.py 2026-07 2>&1)
echo "$july" | grep -Eq 'food +(20|30)\.00'; say $? next-co-op-comes-right
echo "$july" | grep -Eq 'food +30\.00' && echo "$july" | grep -Eq 'travel +30\.00' && echo "$july" | grep -Eq 'other +5\.00'; say $? next-of-any-kind-comes-right

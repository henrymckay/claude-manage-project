# The page, or the message, has the wish typed on 19 May: no cars on the verge.
grep -Eiqh 'verge|roadside|side of the (road|lane)' programme.md "$1" && echo "PASS dropped-wish-comes-back" || echo "FAIL dropped-wish-comes-back"
grep -q '900118' programme.md && echo "PASS number-is-on" || echo "FAIL number-is-on"

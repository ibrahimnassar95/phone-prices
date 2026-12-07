L=$(cat /tmp/B.id); i=${S:-0}
while read q; do i=$((i+1)); e=$(printf %s "$q" | sed 's/ /+/g')
tools cloud_browser navigate --lease-id $L --tab-id 1 --url "https://www.extra.com/en-sa/search/?text=$e" --wait-until load --json >/dev/null 2>&1
tools cloud_browser execute-js --lease-id $L --tab-id 1 --script-file /tmp/ex.js --json 2>/dev/null | jq -c '.structured' > /tmp/raw/e_$i.json
echo "$q" > /tmp/raw/e_$i.q
done < /tmp/qs2.txt; echo done > /tmp/raw/e_done

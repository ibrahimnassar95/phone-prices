L=$(cat /tmp/J.id); i=${S:-0}
while read q; do i=$((i+1)); e=$(printf %s "$q" | sed 's/ /%20/g')
tools cloud_browser navigate --lease-id $L --tab-id 1 --url "https://www.jarir.com/sa-en/catalogsearch/result/?q=$e" --wait-until load --json >/dev/null 2>&1
tools cloud_browser execute-js --lease-id $L --tab-id 1 --script-file /tmp/jx.js --json 2>/dev/null | jq -c '.structured' > /tmp/raw/j_$i.json
echo "$q" > /tmp/raw/j_$i.q
done < /tmp/qs2.txt; echo done > /tmp/raw/j_done

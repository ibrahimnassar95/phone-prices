await new Promise(function(r){setTimeout(r,3500)});
const seen={};const out=[];
document.querySelectorAll('a[href*="/mobiles/"][href*="/p/"]').forEach(function(a){if(seen[a.href])return;seen[a.href]=1;var c=a.closest('li,article,div[class*="product"]')||a;out.push({h:a.href,t:c.innerText.replace(/\s*\n+\s*/g,' | ').slice(0,300)})});
return out;

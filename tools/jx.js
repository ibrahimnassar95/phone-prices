await new Promise(function(r){setTimeout(r,3500)});
const seen={};const out=[];
document.querySelectorAll('a[href*="-smartphones-"],a[href*="-mobile-"]').forEach(function(a){if(seen[a.href]||a.innerText.length<12)return;seen[a.href]=1;out.push({h:a.href,t:a.innerText.replace(/\s*\n+\s*/g,' | ').slice(0,300)})});
return out;

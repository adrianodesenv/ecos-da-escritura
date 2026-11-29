const fs=require('fs');const h=fs.readFileSync(require('path').join(__dirname,'..','index.html'),'utf8');
const js=h.split('<script>')[1].split('</script>')[0];
const cut=js.indexOf('const START');
const code=js.slice(0,cut)+';module.exports={P,REL,ORDER_OLD,ORDER_NEW,THEMES,EP};';
const m={exports:{}};new Function('module',code)(m);
const {P,REL,ORDER_OLD,ORDER_NEW,THEMES,EP}=m.exports;const err=[];
const ids=Object.keys(P);const RE=/\[([^\]|]+)\|([a-z0-9]+)\]/g;
for(const id of ids){for(const x of P[id].text.matchAll(RE)) if(!P[x[2]]) err.push(`link ${id}->${x[2]}`);
 for(const k of ['next','prev']) if(P[id][k]&&!P[P[id][k]]) err.push(`${k} ${id}`);
 if(P[id].t==='old'&&!ORDER_OLD.includes(id)||P[id].t==='new'&&!ORDER_NEW.includes(id)) err.push('order '+id);}
[...ORDER_OLD,...ORDER_NEW].forEach(i=>{if(!P[i])err.push('order? '+i)});
if(new Set(ORDER_OLD).size!==ORDER_OLD.length||new Set(ORDER_NEW).size!==ORDER_NEW.length) err.push('dup order');
REL.forEach(([a,b])=>{if(!P[a]||!P[b])err.push('rel '+a+b)});
THEMES.forEach(t=>(t.ids||[]).forEach(i=>{if(!P[i])err.push('theme '+t.id+' '+i)}));
EP.forEach(e=>e.go.forEach(i=>{if(!P[i])err.push('ep '+e.key+' '+i)}));
const keys=EP.map(e=>e.key); if(new Set(keys).size!==keys.length) err.push('dup ep');
const notheme=ids.filter(i=>!THEMES.some(t=>t.ids&&t.ids.includes(i)));
console.log('textos',ids.length,'rel',REL.length,'ep',EP.length,'sem tema',notheme.join(','),'erros',err);

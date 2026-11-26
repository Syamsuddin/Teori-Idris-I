#!/usr/bin/env python3
"""
build_graph3d.py — tampilan 3D graf pengetahuan graphify (graphify-out/graph.json).

Menulis graphify-out/graph3d.html: satu berkas HTML mandiri (data graf tertanam) yang
merender graf dengan 3d-force-graph (WebGL). Buka langsung di browser, tanpa server.

Jalankan dari root repositori setelah graph.json diperbarui:
    python3 kode/build_graph3d.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "graphify-out", "graph.json")
OUT = os.path.join(ROOT, "graphify-out", "graph3d.html")

g = json.load(open(SRC, encoding="utf-8"))
nodes = [{
    "id": n["id"],
    "l": n.get("label", n["id"]),
    "c": n.get("community", -1),
    "cn": n.get("community_name", ""),
    "t": n.get("file_type", ""),
    "f": n.get("source_file", ""),
    "loc": n.get("source_location") or "",
} for n in g["nodes"]]
links = [{
    "source": e["source"], "target": e["target"],
    "r": e.get("relation", ""), "k": e.get("confidence", ""),
} for e in g.get("links", g.get("edges", []))]
data = json.dumps({"nodes": nodes, "links": links}, ensure_ascii=False, separators=(",", ":"))
data = data.replace("</", "<\\/")

HTML = r"""<!doctype html>
<html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Graf 3D Teori Idris</title>
<style>
:root{--bg:#0b0d12;--panel:#151922ee;--fg:#e6e8ee;--mut:#9aa3b2;--acc:#7cc4ff}
html,body{margin:0;height:100%;background:var(--bg);color:var(--fg);font:13px/1.45 system-ui,-apple-system,sans-serif;overflow:hidden}
#g{position:fixed;inset:0}
#ui{position:fixed;top:12px;left:12px;width:300px;max-width:calc(100vw - 24px);background:var(--panel);border:1px solid #2a3040;border-radius:10px;padding:12px;z-index:2}
#ui h1{font-size:14px;margin:0 0 8px}
#ui input,#ui select{width:100%;box-sizing:border-box;background:#0f1218;color:var(--fg);border:1px solid #2a3040;border-radius:6px;padding:6px 8px;margin:4px 0}
#ui label{display:flex;gap:6px;align-items:center;color:var(--mut);margin:4px 0}
#ui label input{width:auto;margin:0}
#res{max-height:160px;overflow:auto;margin-top:4px}
#res div{padding:3px 4px;cursor:pointer;border-radius:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#res div:hover{background:#222a3a}
#info{position:fixed;right:12px;bottom:12px;width:340px;max-width:calc(100vw - 24px);background:var(--panel);border:1px solid #2a3040;border-radius:10px;padding:12px;z-index:2;display:none;max-height:45vh;overflow:auto}
#info b{color:var(--acc)} #info .m{color:var(--mut)} #info ul{padding-left:16px;margin:6px 0}
#info li{cursor:pointer} #info li:hover{color:var(--acc)}
#stat{color:var(--mut);font-size:12px;margin-top:6px}
button{background:#222a3a;color:var(--fg);border:1px solid #2a3040;border-radius:6px;padding:5px 8px;cursor:pointer}
</style></head><body>
<div id="g"></div>
<div id="ui">
  <h1>Graf 3D Teori Idris</h1>
  <input id="q" placeholder="Cari node (mis. KMR1, spectral_grow, 𝔻)…" autocomplete="off">
  <div id="res"></div>
  <select id="com"><option value="">Semua komunitas</option></select>
  <label><input type="checkbox" id="code" checked> tampilkan node kode (AST)</label>
  <label><input type="checkbox" id="amb"> sorot edge AMBIGUOUS/INFERRED</label>
  <button id="reset">Reset tampilan</button>
  <div id="stat"></div>
</div>
<div id="info"></div>
<script src="https://unpkg.com/3d-force-graph@1.76.0/dist/3d-force-graph.min.js"></script>
<script>
const RAW = __DATA__;
const byId = new Map(RAW.nodes.map(n => [n.id, n]));
const deg = new Map(); const adj = new Map();
RAW.links.forEach(l => {
  for (const [a,b] of [[l.source,l.target],[l.target,l.source]]) {
    deg.set(a,(deg.get(a)||0)+1);
    if(!adj.has(a)) adj.set(a,[]); adj.get(a).push({id:b,r:l.r,k:l.k});
  }
});
RAW.nodes.forEach(n => n.d = deg.get(n.id)||0);
const coms = new Map();
RAW.nodes.forEach(n => { if(!coms.has(n.c)) coms.set(n.c,{name:n.cn||('Komunitas '+n.c),n:0}); coms.get(n.c).n++; });
const sel = document.getElementById('com');
[...coms.entries()].sort((a,b)=>b[1].n-a[1].n).forEach(([c,v])=>{
  const o=document.createElement('option'); o.value=c; o.textContent=`${v.name} (${v.n})`; sel.appendChild(o);
});
function color(c){ const h=(c*137.508)%360; return `hsl(${h},70%,${c<45?60:45}%)`; }
let focus=null, hl=new Set();
const el=document.getElementById('g');
const G = ForceGraph3D()(el)
  .backgroundColor('#0b0d12')
  .nodeId('id')
  .nodeVal(n => 1 + Math.sqrt(n.d))
  .nodeColor(n => hl.size && !hl.has(n.id) ? 'rgba(90,95,110,0.25)' : color(n.c))
  .nodeLabel(n => `<b>${esc(n.l)}</b><br>${esc(n.cn)}<br><span style="opacity:.7">${esc(n.f)} ${esc(n.loc)}</span>`)
  .linkColor(l => {
    if (document.getElementById('amb').checked) return l.k==='AMBIGUOUS'?'#ff5a5a':l.k==='INFERRED'?'#ffb347':'rgba(120,130,150,0.15)';
    if (hl.size) return (hl.has(id(l.source))&&hl.has(id(l.target)))?'#7cc4ff':'rgba(80,85,100,0.08)';
    return 'rgba(140,150,170,0.25)';
  })
  .linkWidth(l => hl.size && hl.has(id(l.source)) && hl.has(id(l.target)) ? 1.2 : 0)
  .linkDirectionalParticles(l => focus && (id(l.source)===focus||id(l.target)===focus) ? 2 : 0)
  .onNodeClick(n => select(n))
  .onBackgroundClick(() => clearSel());
G.d3Force('charge').strength(-30);
function id(x){ return typeof x==='object'?x.id:x; }
function esc(s){ return String(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])); }
function apply(){
  const showCode=document.getElementById('code').checked, c=sel.value;
  const keep=new Set(RAW.nodes.filter(n=>(showCode||n.t!=='code')&&(c===''||String(n.c)===c)).map(n=>n.id));
  const nodes=RAW.nodes.filter(n=>keep.has(n.id));
  const links=RAW.links.filter(l=>keep.has(id(l.source))&&keep.has(id(l.target)));
  G.graphData({nodes,links});
  document.getElementById('stat').textContent=`${nodes.length} node · ${links.length} edge`;
}
function select(n){
  focus=n.id; hl=new Set([n.id,...(adj.get(n.id)||[]).map(x=>x.id)]);
  const dist=120, r=1+dist/Math.hypot(n.x||1,n.y||1,n.z||1);
  G.cameraPosition({x:(n.x||0)*r,y:(n.y||0)*r,z:(n.z||0)*r}, n, 1200);
  const nb=(adj.get(n.id)||[]).slice(0,60).map(x=>{const m=byId.get(x.id);return `<li data-id="${esc(x.id)}">${esc(m?m.l:x.id)} <span class="m">· ${esc(x.r)}${x.k&&x.k!=='EXTRACTED'?' · '+esc(x.k):''}</span></li>`}).join('');
  const info=document.getElementById('info');
  info.innerHTML=`<b>${esc(n.l)}</b><div class="m">${esc(n.cn)} · ${esc(n.t)}</div><div class="m">${esc(n.f)} ${esc(n.loc)}</div><div style="margin-top:6px">${n.d} tetangga</div><ul>${nb}</ul>`;
  info.style.display='block';
  info.querySelectorAll('li').forEach(li=>li.onclick=()=>{const m=G.graphData().nodes.find(x=>x.id===li.dataset.id); if(m) select(m);});
  refresh();
}
function clearSel(){ focus=null; hl=new Set(); document.getElementById('info').style.display='none'; refresh(); }
function refresh(){ G.nodeColor(G.nodeColor()).linkColor(G.linkColor()).linkWidth(G.linkWidth()).linkDirectionalParticles(G.linkDirectionalParticles()); }
const q=document.getElementById('q'), res=document.getElementById('res');
q.oninput=()=>{
  const s=q.value.trim().toLowerCase(); res.innerHTML='';
  if(s.length<2) return;
  G.graphData().nodes.filter(n=>n.l.toLowerCase().includes(s)||n.id.includes(s)).sort((a,b)=>b.d-a.d).slice(0,40).forEach(n=>{
    const d=document.createElement('div'); d.textContent=`${n.l} (${n.d})`; d.title=n.f; d.onclick=()=>select(n); res.appendChild(d);
  });
};
['code','com'].forEach(i=>document.getElementById(i).onchange=()=>{clearSel();apply();});
document.getElementById('amb').onchange=refresh;
document.getElementById('reset').onclick=()=>{clearSel();G.zoomToFit(800);};
window.addEventListener('resize',()=>G.width(innerWidth).height(innerHeight));
apply();
setTimeout(()=>G.zoomToFit(1000),4000);
</script></body></html>
"""

open(OUT, "w", encoding="utf-8").write(HTML.replace("__DATA__", data))
print(f"graph3d.html ditulis: {len(nodes)} node, {len(links)} edge -> {OUT}")

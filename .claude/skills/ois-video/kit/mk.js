// local preview (not the real viewer): helmet css + body template + logic, rendered by a tiny DC interpreter in the page
const fs=require('fs');const [src,out]=process.argv.slice(2);const h=fs.readFileSync(src,'utf8');
const helm=h.slice(h.indexOf('<helmet>')+8,h.indexOf('</helmet>'));
const body=h.slice(h.indexOf('</helmet>')+9,h.indexOf('</x-dc>')).replace(/<sc-(for|if)\b/g,'<template data-sc="$1"').replace(/<\/sc-(for|if)>/g,'</template>'); // <template> is not moved out of <table> by the parser
const si=h.lastIndexOf('<script');const js=h.slice(h.indexOf('>',si)+1,h.lastIndexOf('</script>'));
const rt=`
class DCLogic{constructor(p){this.props=p||{};}setState(o){Object.assign(this.state,typeof o==='function'?o(this.state):o);queueMicrotask(draw)}}
${js}
const tpl=document.getElementById('tpl');let C=new Component(window.PROPS||{});
function look(path,sc){const p=path.split('.');for(let i=sc.length-1;i>=0;i--)if(sc[i][0]===p[0])return p.slice(1).reduce((o,k)=>o==null?o:o[k],sc[i][1]);return p.reduce((o,k)=>o==null?o:o[k],V);}
let V;const HOLE=/\\{\\{\\s*([\\w.$]+)\\s*\\}\\}/g;
function str(s,sc){const m=s.match(/^\\{\\{\\s*([\\w.$]+)\\s*\\}\\}$/);if(m)return look(m[1],sc);return s.replace(HOLE,(_,k)=>{const v=look(k,sc);return v==null?'':v});}
function walk(src,dst,sc){for(const n of src.childNodes){
 if(n.nodeType===3){dst.appendChild(document.createTextNode(str(n.data,sc)));continue}
 if(n.nodeType!==1)continue;const tg=n.dataset&&n.dataset.sc?'sc-'+n.dataset.sc:n.tagName.toLowerCase();
 if(tg==='sc-if'){if(str(n.getAttribute('value'),sc))walk(n.content||n,dst,sc);continue}
 if(tg==='sc-for'){const a=str(n.getAttribute('list'),sc)||[];const as=n.getAttribute('as');for(const it of a)walk(n.content||n,dst,sc.concat([[as,it]]));continue}
 const e=document.createElementNS(n.namespaceURI,n.localName);let rf=null;
 for(const at of n.attributes){const v=str(at.value,sc);
  if(/^on[A-Z]/.test(at.name)||/^on/.test(at.name)&&typeof v==='function'){const ev=at.name.slice(2).toLowerCase();if(typeof v==='function'){(e.__h=e.__h||{})[ev]=v;}continue}
  if(at.name==='ref'){if(typeof v==='function')e.__rf=v;continue}if(v===false||v==null)continue; e.setAttribute(at.name,v===true?'':v);}
 if(tg==='input'||tg==='textarea'){const v=n.getAttribute('value');if(v)e.__v=str(v,sc)}
 walk(n,e,sc);dst.appendChild(e);}}
// patch the live DOM in place (like the real viewer), so CSS entry animations do not restart on every state change
const EVS=new Set();function hook(ev){if(EVS.has(ev))return;EVS.add(ev);document.addEventListener(ev,x=>{if(!x.bubbles){const f=x.target.__h&&x.target.__h[ev];if(f)f(x);return}for(let t=x.target;t&&t!==document;t=t.parentNode){const f=t.__h&&t.__h[ev];if(f){f(x);if(x.cancelBubble)break;}}},true)}
function fin(e){if(e.__h)for(const k in e.__h)hook(k);if(e.__v!==undefined&&e.value!==e.__v)e.value=e.__v;if(e.__rf)e.__rf(e)}
function morph(o,n){const oc=[...o.childNodes],nc=[...n.childNodes];
 for(let i=0;i<nc.length;i++){const a=oc[i],b=nc[i];
  if(!a){o.appendChild(b);b.nodeType===1&&deep(b);continue}
  if(a.nodeType===3&&b.nodeType===3){if(a.data!==b.data)a.data=b.data;continue}
  if(a.nodeType===1&&b.nodeType===1&&a.namespaceURI===b.namespaceURI&&a.localName===b.localName){
   for(const at of [...a.attributes])if(!b.hasAttribute(at.name))a.removeAttribute(at.name);
   for(const at of b.attributes)if(a.getAttribute(at.name)!==at.value)a.setAttribute(at.name,at.value);
   a.__h=b.__h;a.__v=b.__v;a.__rf=b.__rf;morph(a,b);fin(a);continue}
  o.replaceChild(b,a);b.nodeType===1&&deep(b)}
 for(let i=nc.length;i<oc.length;i++)oc[i].remove()}
function deep(e){fin(e);for(const c of e.querySelectorAll('*'))fin(c)}
function draw(){V=C.renderVals();const r=document.getElementById('root');const f=document.createElement('div');walk(tpl.content,f,[]);morph(r,f);}
if(!C.state)C.state={};draw();if(C.componentDidMount)C.componentDidMount();window.APP=C;`;
fs.writeFileSync(out,`<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="tajawal.css">${helm.replace(/<link[^>]*fonts[^>]*>/g,'')}<style>body{margin:0}</style></head><body><div id="root"></div><template id="tpl">${body}</template><script>${rt}</script></body></html>`);

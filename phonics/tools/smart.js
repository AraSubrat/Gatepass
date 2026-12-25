/* ---------- any letters at all, read as one smooth word ---------- */
const ONS=new Set('b d f g h j k l m n p r s t v w y z ch sh th qu bl br dr dw fl fr gl gr kl kr pl pr sk sl sm sn sp st skr spl spr str skw sw thr tr tw shr'.split(' '));
const CODA=new Set('b d f g j k l m n p s t v z x ch sh th ng nd nt nk mp st sk sp ft lt ld lk lp lf pt kt ts ps ks nz mz lz dz bz gz nch nj ns mpt lpt nts nds mps nkt nks sts skt kst cht sht kts pts fts lts lds lps lks ncht vd zd md gd bd jd ngz ngd vz fs ths lm lv lth nth'.split(' '));
const isV=c=>!!c&&'aeiou'.includes(c);
/* letters -> sounds: [{c}|{v}], each with the letters it came from */
function sounds(s){
  const o=[], n=s.length, at=(i,t)=>s.startsWith(t,i), end=(i,t)=>at(i,t)&&i+t.length==n; let i=0;
  const C=(c,k)=>{o.push({c});i+=k}, W=(v,k)=>{o.push({v});i+=k}, hadV=()=>o.some(q=>q.v);
  while(i<n){
    const a=s[i], b=s[i+1]||'', d=s[i+2]||'', p=s[i-1]||'';
    if(isV(a)||a=='y'&&i>0&&!isV(b)){
      // endings
      if(end(i,'ed')&&hadV()&&n>3){ if('td'.includes(p)){W('e',1);continue} C(o.at(-1).v||'bdgjlmnvz'.includes(o.at(-1).c)?'d':'t',2); continue }
      if(end(i,'es')&&hadV()&&n>3){ if(['s','z','x','ch','sh','j'].includes(o.at(-1).c)){W('i',1);C('z',1)} else {i++;C(o.at(-1).v||'bdgjlmnvz'.includes(o.at(-1).c)?'z':'s',1)} continue }
      if(end(i,'e')&&hadV()&&!isV(p)){ i++; continue }                       // silent e
      if(end(i,'ey')){ W(hadV()?'ee':'ai',2); continue }
      if(at(i,'eigh')){ W('ai',4); continue } if(at(i,'igh')){ W('ie',3); continue }
      if(end(i,'ough')||end(i,'aught')||end(i,'ought')){ W('or',s.indexOf('gh',i)+2-i); continue }
      if(a=='a'&&(end(i,'all')||end(i,'alls')||at(i,'alk'))){ o.push({v:'or'}); i+=at(i,'alk')?2:1; continue }
      if(a=='o'&&(end(i,'old')||end(i,'olds'))){ W('oa',1); continue }
      if('aou'.includes(a)&&at(i+1,'tion')){ W({a:'ai',o:'oa',u:'oo'}[a],1); continue }
      if(end(i+1,'ing')&&!isV(p)){ W({a:'ai',e:'ee',i:'ie',o:'oa',u:'oo',y:'ee'}[a],1); continue }
      // a vowel, one consonant, e at the end: the vowel says its name
      const m=s.slice(i).match(/^([aeiouy])(th|st|[bcdfgjklmnpstvz])(e|es|ed|er|ers|ing)$/);
      if(m&&!isV(p)&&!(m[3][0]=='i'||m[3].startsWith('er'))&&!(m[3]=='ed'&&n<5)&&!(m[2]=='st'&&a!='a')){ W({a:'ai',e:'ee',i:'ie',o:'oa',u:'oo',y:'ie'}[a],1); continue }
      const r=s.slice(i).match(/^([aeiouy])re(s|d)?$/); if(r&&!isV(p)&&hadV()+i>0){ if(a=='o'){W('or',3)} else {o.push({v:{a:'ai',e:'ee',i:'ie',u:'oo',y:'ie'}[a]});W('er',3)} continue }
      const two=a+b, T={ai:'ai',ay:'ai',ei:'ai',ea:'ee',ee:'ee',oa:'oa',oe:'oa',oo:'oo',ou:'ow',oi:'oy',oy:'oy',au:'or',aw:'or',ue:'oo',ui:'oo',ew:'oo',aa:'a',ii:'i',uu:'u'}[two];
      if(two=='ea'&&d=='r'||two=='ee'&&d=='r'){ o.push({v:'ee'}); W('er',3); continue } if(two=='ai'&&d=='r'){ o.push({v:'ai'}); W('er',3); continue }
      if((two=='oo'||two=='oa'||two=='ou')&&d=='r'){ W('or',3); continue } if(two=='oo'&&d=='k'){ W('uu',2); continue }
      if(T){ W(T,2); continue }
      if(two=='ow'){ W(isV(d)||i+2<n&&d!='s'?'ow':'lnr'.includes(p)&&p||at(i-2,'sh')||hadV()?'oa':'ow',2); continue }
      if(two=='ie'){ W(i+2>=n-1&&n<=5?'ie':'ee',2); continue }
      if(b=='r'&&!(isV(d)||d=='r'||d=='y')){ W(p=='w'&&a=='o'?'er':p=='w'&&a=='a'?'or':{a:'ar',o:'or',e:'er',i:'er',u:'er',y:'er'}[a],2); continue }
      if(a=='y'){ W(i==n-1?hadV()?'ee':'ie':'i',1); continue }
      if(i==n-1&&hadV()&&n>3){ W({a:'u',i:'ee',o:'oa',u:'oo',e:'ee'}[a],1); continue }
      W(a,1); continue;
    }
    if(end(i,'le')&&i>1&&!isV(p)&&p!='l'){ o.push({v:'u',sep:1}); C('l',2); continue }
    if(at(i,'tion')||at(i,'sion')){ C('sh',2); o.push({v:'u'}); i++; continue }
    if(at(i,'tch')){ C('ch',3); continue } if(at(i,'dge')){ C('j',i+3==n?3:2); continue }
    if(i==0){ if(a=='k'&&b=='n'||a=='g'&&b=='n'){ C('n',2); continue } if(at(0,'wr')){ C('r',2); continue } if(a=='x'&&isV(b)){ C('z',1); continue } }
    if(end(i,'mb')&&hadV()){ C('m',2); continue } if(at(i,'gh')){ i==0?C('g',2):i+=2; continue }
    const P={ch:'ch',sh:'sh',th:'th',ng:'ng',qu:'qu',ck:'k',wh:'w',ph:'f'}[a+b];
    if(P){ if(P=='ng'&&(isV(d)&&!at(i+2,'ing'))){ if(d=='e'&&i+3==n){ C('nj',3); continue } C('ng',1); continue } C(P,2); continue }
    if(a==b){ C(a=='c'?'k':a=='q'?'k':a,2); continue }
    if(a=='c'){ C((b=='e'||b=='i'||b=='y')&&(i>0||n>3)?'s':'k',1); continue }        // "ci" on its own stays ki
    if(a=='g'&&(b=='y'||b=='e')&&(i>0&&n>3)&&!end(i,'ger')){ C('j',1); continue }
    if(a=='q'){ C('k',1); continue }
    if(a=='s'&&i==n-1&&hadV()&&n>3&&p!='s'){ const q=o.at(-1); C(q.v&&!V5.includes(q.v)||'b d g j l m n v ng'.split(' ').includes(q.c)?'z':'s',1); continue }
    if(a=='h'&&i>0&&isV(p)&&!isV(b)){ i++; continue }
    if(a=='n'&&(b=='k'||b=='x'||b=='g'&&d)){ C('ng',1); continue }
    C(a,1);
  } return o;
}
const V5=['a','e','i','o','u'];
/* sounds -> syllables on.vowel.ending, as many letters as possible at the start of the next one */
function syllables(o){
  const out=[], vs=o.flatMap((q,i)=>q.v?[i]:[]); if(!vs.length) return o.map(q=>'c.'+q.c);
  const blend=L=>L.join('').replace('squ','skw'), cut=(L)=>{ for(let k=Math.max(0,L.length-3);k<=L.length;k++){ const j=blend(L.slice(k)); if(k==L.length||ONS.has(j)) return k } };
  let on=[]; const first=o.slice(0,vs[0]).map(q=>q.c); { const k=cut(first); out.push(...first.slice(0,k).map(c=>'c.'+c)); on=first.slice(k) }
  vs.forEach((vi,j)=>{ const next=vs[j+1], L=o.slice(vi+1,next??o.length).map(q=>q.c);
    let k=next==null?L.length:o[next].sep&&L.length>1?L.length-1:cut(L); let co=L.slice(0,k), extra=[];
    const nm=()=>co.join('').replace(/^ngk/,'nk').replace(/^x(?=.)/,'ks').replace(/^ndz$/,'nds').replace(/^ldz$/,'lds'); while(co.length>1&&!CODA.has(nm())) extra.unshift(co.pop());
    out.push(`${blend(on)||'0'}.${o[vi].v}.${nm()}`,...extra.map(c=>'c.'+c)); on=L.slice(k) });
  return out;
}
/* one syllable -> the recording of it, or two that are joined inside the vowel; a cluster nobody recorded is said piece by piece */
const bits=z=>z.replace(/^nk/,'ngk').match(/ch|sh|th|ng|qu|./g)||[];
function fit(k,has){
  if(has(k)||k[0]=='c'&&k[1]=='.') return [k]; let [a,v,z]=k.split('.'), pre=[], post=[];
  if(a!='0'&&!has(`${a}.${v}.`)){ const b=bits(a); a=b.pop(); if(!has(`${a}.${v}.`)){b.push(a);a='0'} pre=b }
  if(z&&!has(`0.${v}.${z}`)){ const b=bits(z); z=b.shift(); if(!has(`0.${v}.${z}`)){b.unshift(z);z=''} post=b }
  const q=`${a}.${v}.${z}`, c=b=>b.map(x=>'c.'+x);
  return [...c(pre),has(q)?q:`${a}.${v}.~0.${v}.${z}`,...c(post)];
}
const smart=(s,has)=>syllables(sounds(s)).flatMap(k=>fit(k,has));
if(typeof module!='undefined') module.exports={sounds,syllables,fit,smart,ONS,CODA};

const {syllables}=require('./smart.js');
const V={æ:'a',ɛ:'e',ɪ:'i',ɒ:'o',ɑ:'o',ʌ:'u',i:'ee',u:'oo',A:'ai',O:'oa',I:'ie',W:'ow',Y:'oy',ʊ:'uu',ɔ:'or',ə:'u',ɐ:'u',ᵊ:'u',ᵻ:'i'},C={ɡ:'g',ɹ:'r',j:'y',ʧ:'ch',ʤ:'j',ʃ:'sh',ʒ:'sh',θ:'th',ð:'th',ŋ:'ng',ɾ:'t',ʔ:'t'};
function ph(p){ const o=[],a=[...p.replace(/tʃ/g,'ʧ').replace(/dʒ/g,'ʤ').replace(/[ˈˌː]/g,'')];
 for(let i=0;i<a.length;i++){const c=a[i],n=a[i+1];
  if(n=='ɹ'&&'ɑɔɜəɛɪʊ'.includes(c)&&!(V[a[i+2]])){ if(c=='ɛ')o.push({v:'ai'},{v:'er'});else if(c=='ɪ')o.push({v:'ee'},{v:'er'});else o.push({v:{ɑ:'ar',ɔ:'or',ʊ:'or'}[c]||'er'});i++;continue}
  if(c=='ɜ'){o.push({v:'er'});if(n=='ɹ')i++;continue}
  if(c=='ə'&&n=='ɹ'){o.push({v:'er'});i++;continue}
  if(V[c]){o.push({v:V[c]});continue}
  if(c=='k'&&n=='w'){o.push({c:'qu'});i++;continue}
  o.push({c:C[c]||c})}
 return o}
exports.units=p=>syllables(ph(p));exports.ph=ph;

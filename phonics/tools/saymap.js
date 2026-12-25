// pronunciations the spelling rules would get wrong -> say.json ; and check that every sound asked for exists
const fs=require('fs'),{syllables,sounds,fit,smart}=require('./smart.js'),{units}=require('./ipa.js');
const C=JSON.parse(fs.readFileSync('/home/user/Gatepass/phonics/snd/index.json')).clips,NEW=new Set(fs.readFileSync('unitkeys.txt','utf8').trim().split('\n'));
const has=k=>k in C||NEW.has(k),miss={};const chk=(w,ks)=>ks.flatMap(k=>k.split('~')).forEach(k=>{if(!has(k))(miss[k]??=[]).push(w)});
const D=JSON.parse(fs.readFileSync('dic.json')).words,say={};
for(const [w,p] of D){const a=syllables(sounds(w)).join(' '),b=units(p).join(' ').replace(/\bqu(?=\.)/g,'qu');if(/undefined|NaN/.test(b))throw w;if(a!=b)say[w]=b;chk(w,units(p).flatMap(k=>fit(k,has)));chk(w,smart(w,has))}
let seed=7;const rnd=n=>(seed=(seed*1103515245+12345)%2147483648)%n;let long=0;
for(let i=0;i<60000;i++){let s='';for(let k=1+rnd(8);k;k--)s+=rnd(5)<2?'aeiou'[rnd(5)]:'abcdefghijklmnopqrstuvwxyz'[rnd(26)];const a=smart(s,has);if(!a.length)console.log('EMPTY',s);chk(s,a)}
fs.writeFileSync('say.json',JSON.stringify(say));console.log('corrections',Object.keys(say).length,fs.statSync('say.json').size,'bytes; sounds missing',Object.keys(miss).length,Object.entries(miss).slice(0,40).map(([k,v])=>k+':'+v.length+':'+v[0]).join('  '));

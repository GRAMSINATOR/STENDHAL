'use strict';
const data=JSON.parse(document.getElementById('data').textContent);
function make(tag,where,cls,words){
 const x=document.createElement(tag);if(cls)x.className=cls;if(words)x.textContent=words;where.append(x);return x;
}
function setup(d){
 const c=data.find(v=>v.key===d.dataset.key), root=d.querySelector('.work');
 const grid=make('div',root,'grid'), actions=make('div',root,'actions');
 const sels=[],texts=[],labels=[];
 const choice=(v)=>v.id.toUpperCase()+' · '+v.name;
 function option(v,s){s.add(new Option(choice(v),v.id))}
 function show(i){
  const n=sels[i].selectedIndex;
  texts[i].textContent=c.variants[n].text;
  labels[i].textContent=n<c.parents.length?(c.parents[n].length?'Compare with '+c.parents[n].map(j=>c.key.toUpperCase()+j).join(' and '):'Opening draft'):'Your branch from '+c.variants[n].parent.toUpperCase();
 }
 for(let i=0;i<2;i++){
  const col=make('div',grid),lab=make('label',col,'',i?'Second text':'First text'),s=make('select',col);
  s.id=c.key+i;lab.htmlFor=s.id;sels.push(s);
  c.variants.forEach(v=>option(v,s));s.selectedIndex=c.pair[i]-1;
  labels.push(make('div',col,'parent'));texts.push(make('pre',col));s.onchange=()=>show(i);show(i);
 }
 const start=make('button',actions,'','Rewrite second text'),state=make('span',actions,'','Edits stay in this tab until you download them.');
 state.setAttribute('role','status');
 const panel=make('div',root);panel.hidden=true;
 const l=make('label',panel,'','New draft'),ed=make('textarea',panel);ed.id='draft'+c.key;l.htmlFor=ed.id;
 const tools=make('div',panel,'actions'),add=make('button',tools,'','Keep as variant'),download=make('button',tools,'','Download text'),cancel=make('button',tools,'','Cancel');
 let from,base;
 start.onclick=()=>{from=sels[1].value;base=ed.value=texts[1].textContent;panel.hidden=false;start.disabled=true;l.textContent='Working from '+from.toUpperCase();ed.focus()};
 function end(){panel.hidden=true;start.disabled=false;start.focus()}
 cancel.onclick=()=>{if(ed.value===base||confirm('Discard this unsaved draft?'))end()};
 function save(body,file){
  const a=document.createElement('a'),url=URL.createObjectURL(new Blob([body+'\n'],{type:'text/plain;charset=utf-8'}));a.href=url;a.download=file;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000)
 }
 download.onclick=()=>save(ed.value,'draft-from-'+from+'.txt');
 add.onclick=()=>{
  if(!ed.value.trim()){ed.focus();return}
  const id=c.key+'x'+(c.variants.length-c.parents.length+1),v={id,name:'Your draft',text:ed.value,parent:from};
  c.variants.push(v);sels.forEach(s=>option(v,s));sels[0].value=from;sels[1].value=id;show(0);show(1);link.hidden=false;state.textContent='Variant '+id.toUpperCase()+' added in this tab. Download to keep it.';end()
 };
 const link=make('button',actions,'','Download my variants');link.hidden=true;
 link.onclick=()=>save(c.variants.slice(c.parents.length).map(v=>'## '+v.id.toUpperCase()+' from '+v.parent.toUpperCase()+'\n\n'+v.text).join('\n\n'),c.key+'-variants.txt');
}
for (const d of document.querySelectorAll('.tool'))setup(d);
if(document.documentElement)document.documentElement.classList.add('ready');

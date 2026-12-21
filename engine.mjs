export const GAMES = Object.freeze([
 ['free','フリーダイス'],['40k','Warhammer 40K'],['aos','Age of Sigmar'],['spearhead','スピアヘッド'],['kt','キルチーム'],['uw','アンダーワールド']
]);
export const VERSION='0.1.0';
export function randomInt(max) {
 if (!Number.isInteger(max)||max<1||max>256) throw Error('invalid range');
 const limit=256-(256%max), b=new Uint8Array(1);
 do { crypto.getRandomValues(b); } while(b[0]>=limit);
 return b[0]%max;
}
export function roll(sides=6,rng=randomInt){return rng(sides)+1}
export function shuffle(arr,rng=randomInt){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=rng(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
export function lastCount(n){return n<=0?0:n<=10?1:n<=20?2:3}
export function plan(indices,stages=6,rng=randomInt){
 const order=shuffle(indices,rng),l=lastCount(order.length),normal=order.slice(0,order.length-l),final=order.slice(order.length-l),g=Math.min(normal.length,stages-1);
 return {waves:Array.from({length:g},(_,i)=>normal.slice(Math.floor(i*normal.length/g),Math.floor((i+1)*normal.length/g))),final};
}
export function classify(value,settings){
 if(settings.mode!=='each')return 'neutral';
 if(value+settings.modifier<settings.target)return 'fail';
 return settings.sides===6&&value===6?'crit':'pass';
}
export function summary(dice,s){
 const active=dice.filter(d=>!d.removed), values=active.map(d=>d.value);
 const successes=values.filter(v=>['pass','crit'].includes(classify(v,s))).length;
 const sum=values.reduce((a,b)=>a+b,0);
 return {count:active.length,successes,failures:s.mode==='each'?active.length-successes:0,sixes:values.filter(v=>s.sides===6&&v===6).length,sum,total:sum+s.modifier,passed:s.mode==='sum'?sum+s.modifier>=s.target:null};
}
export function reroll(dice,indices,s,rng=randomInt){
 const ids=new Set(indices);return dice.map((d,i)=>ids.has(i)&&!d.removed?{...d,value:roll(s.sides,rng),previous:d.value}: {...d});
}
export function removeFailures(dice,s){return dice.map(d=>({...d,removed:d.removed||classify(d.value,s)==='fail'}))}
export const defaultSettings={game:'free',label:'',count:10,sides:6,mode:'each',target:4,modifier:0,stages:6,speed:'normal',sound:false};

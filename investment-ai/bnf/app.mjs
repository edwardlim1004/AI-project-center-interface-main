import {parseCSV,analyze} from './core.mjs';
const $=id=>document.getElementById(id);
const fmt=x=>x===null?'—':x.toFixed(2);
function clear(){for(const id of ['metrics','trades','chart'])$(id).replaceChildren();}
function run(raw,label){
 clear();
 try{
 const cfg=Object.fromEntries(['period','threshold','take','stop','hold','cost'].map(k=>[k,$(k).valueAsNumber]));
 const rows=parseCSV(raw),result=analyze(rows,cfg),m=result.metrics;
 $('status').textContent=label+' | '+rows[0].date+' ~ '+rows.at(-1).date+' | '+rows.length+'개 거래일 | 미청산 '+(result.openPosition?'1':'0')+' | 대기 신호 '+(result.pending?.type||'없음');
 for(const [name,v] of [['완료 거래',m.count],['승률 (%)',fmt(m.winRate)],['평균 순수익 (%)',fmt(m.mean)],['Profit Factor',fmt(m.profitFactor)],['평가 수익률 (%)',fmt(m.markedReturn)],['MDD (%)',fmt(m.mdd)]]){
 const d=document.createElement('div');d.className='kpi';d.append(name);const b=document.createElement('b');b.textContent=v;d.append(b);$('metrics').append(d);
 }
 for(const t of result.trades){const tr=document.createElement('tr');for(const val of [t.signalDate,t.entryDate,t.exitDate,fmt(t.net)+'%',t.reason]){const td=document.createElement('td');td.textContent=val;tr.append(td)}$('trades').append(tr)}
 const pts=result.series.filter(x=>x.deviation!==null),vals=pts.map(x=>x.deviation),lo=Math.min(0,cfg.threshold,...vals),hi=Math.max(0,cfg.threshold,...vals),y=v=>190-(v-lo)/(hi-lo||1)*165,x=i=>40+i/Math.max(1,pts.length-1)*730;
 const ns='http://www.w3.org/2000/svg';function draw(tag,attrs,content){const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(content)e.textContent=content;$('chart').append(e)}
 for(const [v,color] of [[0,'#8292ad'],[cfg.threshold,'#f5aa63']]){draw('line',{x1:40,x2:770,y1:y(v),y2:y(v),stroke:color,'stroke-dasharray':'5 4'});draw('text',{x:4,y:y(v)+4,fill:color,'font-size':11},v+'%')}
 draw('polyline',{points:pts.map((p,i)=>x(i)+','+y(p.deviation)).join(' '),stroke:'#8ab5ff','stroke-width':2,fill:'none'});
 }catch(e){clear();$('status').textContent='분석 실패: '+e.message}
}
$('run').onclick=async()=>{clear();try{const f=$('file').files[0];if(!f)throw Error('CSV를 선택하세요.');if(f.size>5e6)throw Error('5MB 이하 CSV만 지원합니다.');run(await f.text(),'사용자 입력 · 출처 미검증')}catch(e){$('status').textContent=e.message}};
$('demo').onclick=()=>{let lines=['date,open,close'];for(let i=0;i<100;i++){const date=new Date(Date.UTC(2020,0,1+i)).toISOString().slice(0,10),p=i<30?100:i<35?60:i<42?68:100;lines.push(date+','+p+','+p)}run(lines.join('\n'),'가상 데이터 (달력일 · 실거래일 아님)')};

export function parseCSV(raw) {
 const lines=raw.trim().split(/\r?\n/).map(x=>x.trim());
 if(lines[0].replace(/^\uFEFF/,"").toLowerCase()!=="date,open,close") throw Error("CSV 헤더: date,open,close");
 const rows=lines.slice(1).map((line,i)=>{
  const fields=line.split(",").map(x=>x.trim());
  const [date,o,c]=fields, open=Number(o),close=Number(c);
  if(fields.length!==3||!/^\d{4}-\d{2}-\d{2}$/.test(date)||!Number.isFinite(Date.parse(date))||new Date(date).toISOString().slice(0,10)!==date||!Number.isFinite(open)||!Number.isFinite(close)||open<=0||close<=0)throw Error("잘못된 행: "+(i+2));
  return {date,open,close};
 });
 for(let i=1;i<rows.length;i++)if(rows[i].date<=rows[i-1].date)throw Error("날짜 오름차순 및 중복 금지");
 return rows;
}

export function analyze(rows, cfg={}) {
 const {period=25,threshold=-20,take=3,stop=3,hold=5,cost=0.2}=cfg;
 if(!Number.isInteger(period)||period<2||period>250||!Number.isInteger(hold)||hold<1||hold>100||![threshold,take,stop,cost].every(Number.isFinite)||threshold>=0||threshold<=-100||take<=0||stop<=0||stop>=100||cost<0||cost>=100)throw Error("설정값 범위 오류");
 if(rows.length<period+1)throw Error("최소 "+(period+1)+"개 거래일 필요");
 let pos=null,pending=null, sum=0, equity=1,peak=1,mdd=0;
 const trades=[],series=[];
 for(let i=0;i<rows.length;i++){
  const row=rows[i];
  if(pending?.type==="exit"){
   const gross=(row.open/pos.price-1)*100, net=gross-cost;
   trades.push({signalDate:pos.signalDate,entryDate:pos.date,exitDate:row.date,entry:pos.price,exit:row.open,net,reason:pending.reason});
   equity*=1+net/100;pos=null;pending=null;
  }else if(pending?.type==="entry"){
   pos={price:row.open,date:row.date,index:i,signalDate:pending.date};pending=null;
  }
  sum+=row.close;if(i>=period)sum-=rows[i-period].close;
  const ma=i>=period-1?sum/period:null, deviation=ma===null?null:(row.close/ma-1)*100;
  const marked=pos?equity*(row.close/pos.price-cost/100):equity;
  peak=Math.max(peak,marked);mdd=Math.max(mdd,(1-marked/peak)*100);
  series.push({date:row.date,close:row.close,ma,deviation,equity:marked});
  if(pos){const ret=(row.close/pos.price-1)*100; const reason=ret>=take?"take":ret<=-stop?"stop":i-pos.index+1>=hold?"time":null;if(reason)pending={type:"exit",reason};}
  else if(deviation!==null&&deviation<=threshold)pending={type:"entry",date:row.date};
 }
 const n=trades.length,wins=trades.filter(t=>t.net>0),losses=trades.filter(t=>t.net<0);
 const gain=wins.reduce((s,t)=>s+t.net,0),loss=-losses.reduce((s,t)=>s+t.net,0);
 return {series,trades,openPosition:pos,pending,metrics:{count:n,winRate:n?wins.length/n*100:null,mean:n?(gain-loss)/n:null,profitFactor:loss?gain/loss:null,realizedReturn:(equity-1)*100,markedReturn:(series.at(-1).equity-1)*100,mdd}};
}

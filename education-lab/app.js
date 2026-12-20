const $=id=>document.getElementById(id);
const sample={title:"DRAM은 왜 데이터를 새로 고칠까?",summary:"DRAM은 전하를 이용해 데이터를 저장합니다. 전하가 줄어들기 전에 주기적으로 상태를 복원합니다.",body:"DRAM은 작업 중 필요한 정보를 잠시 저장합니다. 일반적인 DRAM 셀의 커패시터에 저장된 전하는 시간이 지나며 누설됩니다. 새로 고침 회로가 이를 복원합니다. 전원이 꺼지면 데이터는 사라집니다.",source:"https://www.micron.com/educatorhub/courses/how-dram-memory-works",questions:[{q:"DRAM에 새로 고침이 필요한 이유는?",options:["전하 누설","파일 압축","네트워크 지연"],answer:0,why:"저장 전하가 줄어들기 때문입니다."}]};
const el=(tag,txt)=>{const e=document.createElement(tag);if(txt!==undefined)e.textContent=txt;return e};
function addQuestion(q={q:"",options:["",""],answer:0,why:""}){
 const f=el("fieldset"), legend=el("legend","문제");f.append(legend);
 function field(label,value){let l=el("label",label),i=el("textarea");i.rows=2;i.value=value;l.append(i);f.append(l);return i}
 let a=field("질문",q.q),b=field("보기 (줄마다 하나)",q.options.join("\n")),c=field("정답 번호 (첫 번째는 1)",String(q.answer+1)),d=field("해설",q.why||"");
 let del=el("button","문제 삭제");del.onclick=()=>{f.remove();refresh()};f.append(del);
 f.read=()=>({q:a.value,options:b.value.split("\n").map(x=>x.trim()).filter(Boolean),answer:Number(c.value)-1,why:d.value});
 $("questions").append(f);
}
function load(d){
 if(!d||!["title","summary","body","source"].every(k=>typeof d[k]==="string")||!Array.isArray(d.questions)||!d.questions.every(q=>q&&typeof q.q==="string"&&Array.isArray(q.options)&&q.options.every(x=>typeof x==="string")&&Number.isInteger(q.answer)))throw Error("형식 오류");
 for(let k of ["title","summary","body","source"])$(k).value=d[k];
 $("questions").replaceChildren();d.questions.forEach(addQuestion);refresh();
}
function read(){return {...Object.fromEntries(["title","summary","body","source"].map(k=>[k,$(k).value.trim()])),questions:[...$("questions").children].map(f=>f.read())}}
function validate(d){if(!d.title||!d.summary||!d.body||!d.questions.length)throw Error("제목·설명·본문·문제를 입력하세요.");if(d.source&&!/^https:\/\//i.test(d.source))throw Error("참고 URL은 HTTPS를 사용하세요.");if(d.questions.some(q=>!q.q||q.options.length<2||!Number.isInteger(q.answer)||q.answer<0||q.answer>=q.options.length))throw Error("문제와 정답 번호를 확인하세요.");}
function plain(d){return [d.title,d.summary,d.body,...d.questions.map((q,i)=>[i+1+". "+q.q,...q.options.map((o,j)=>(j+1)+". "+o),"정답 "+(q.answer+1)+" · "+q.why].join("\n")),"참고 "+d.source].join("\n\n")}
function refresh(){let d=read();$("preview").textContent=plain(d);try{validate(d);$("status").textContent="저장 준비 완료"}catch(e){$("status").textContent=e.message}}
function save(name,content,type){let url=URL.createObjectURL(new Blob([content],{type})),a=el("a");a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
$("html").onclick=()=>{try{let d=read();validate(d);let qs=d.questions.map((q,i)=>'<fieldset><legend>'+esc(q.q)+'</legend>'+q.options.map((o,j)=>'<label><input type="radio" name="q'+i+'" value="'+j+'"> '+esc(o)+'</label>').join("")+'<details><summary>해설</summary>'+esc(q.why)+'</details></fieldset>').join("");
let page='<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(d.title)+'</title><style>body{max-width:760px;margin:2rem auto;padding:1rem;font:18px/1.6 system-ui}fieldset{margin:1rem 0}label{display:block}</style><h1>'+esc(d.title)+'</h1><p>'+esc(d.summary)+'</p><article style="white-space:pre-wrap">'+esc(d.body)+'</article><h2>확인 퀴즈</h2>'+qs+'<button id="check">채점</button><p id="score"></p><p>'+esc(d.source)+'</p><script>const answers='+JSON.stringify(d.questions.map(q=>q.answer))+';document.getElementById("check").onclick=()=>{let n=0;answers.forEach((a,i)=>{let s=document.querySelector(\'input[name="q\'+i+\'"]:checked\');if(s&&Number(s.value)===a)n++});document.getElementById("score").textContent=n+" / "+answers.length};<\/script></html>';
save("lesson.html",page,"text/html;charset=utf-8")}catch(e){$("status").textContent=e.message}};
$("json").onclick=()=>{try{let d=read();validate(d);save("lesson.json",JSON.stringify(d,null,2),"application/json")}catch(e){$("status").textContent=e.message}};
$("copy").onclick=async()=>{try{let d=read();validate(d);await navigator.clipboard.writeText(plain(d));$("status").textContent="복사했습니다."}catch(e){$("status").textContent="복사할 수 없습니다. 미리보기에서 텍스트를 선택하세요."}};
$("import").onchange=async e=>{try{let f=e.target.files[0];if(f)load(JSON.parse(await f.text()))}catch(err){$("status").textContent="JSON을 확인하세요."}};
$("add").onclick=()=>{addQuestion();refresh()};
document.addEventListener("input",refresh);load(sample);

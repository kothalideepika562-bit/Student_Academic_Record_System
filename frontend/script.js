const API="http://127.0.0.1:8000";let records=[],editingId=null;
const $=id=>document.getElementById(id);
async function load(){let r=await fetch(API+"/records");records=await r.json();render(records)}
function render(data){$("recordsBody").innerHTML=data.map(r=>`<tr><td>${r.id}</td><td>${r.roll_no}</td><td>${r.name}</td><td>${r.course}</td><td>${r.year}</td><td>${r.semester}</td><td>${r.subject}</td><td>${r.marks}</td><td>${r.attendance}%</td><td><b>${r.grade}</b></td><td><button onclick="edit(${r.id})">Edit</button> <button class="del" onclick="del(${r.id})">Delete</button></td></tr>`).join("")}
$("recordForm").onsubmit=async e=>{e.preventDefault();let data={roll_no:$("roll_no").value,name:$("name").value,course:$("course").value,year:$("year").value,semester:$("semester").value,subject:$("subject").value,marks:+$("marks").value,attendance:+$("attendance").value};let url=editingId?`${API}/records/${editingId}`:API+"/records";await fetch(url,{method:editingId?"PUT":"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});reset();load()};
function edit(id){let r=records.find(x=>x.id===id);editingId=id;for(let k of ["roll_no","name","course","year","semester","subject","marks","attendance"])$(k).value=r[k];$("recordForm").querySelector("button").textContent="Update Record";$("cancelBtn").hidden=false}
async function del(id){if(confirm("Delete this record?")){await fetch(`${API}/records/${id}`,{method:"DELETE"});load()}}
function reset(){editingId=null;$("recordForm").reset();$("recordForm").querySelector("button").textContent="Add Record";$("cancelBtn").hidden=true}
$("cancelBtn").onclick=reset;
$("search").oninput=e=>{let q=e.target.value.toLowerCase();render(records.filter(r=>[r.roll_no,r.name,r.subject].some(x=>String(x).toLowerCase().includes(q))))};
load();

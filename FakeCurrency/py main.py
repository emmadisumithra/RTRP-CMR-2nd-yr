<!DOCTYPE html>
<html>
<head>
<title>Smart Blood Bank</title>

<style>
body {
    font-family: Arial;
    margin: 0;
    background: #eef2f3;
}

/* HEADER */
header {
    background: linear-gradient(to right, #c0392b, #e74c3c);
    color: white;
    padding: 15px;
    text-align: center;
    font-size: 26px;
}

/* NAV */
nav {
    background: #2c3e50;
    text-align: center;
    padding: 10px;
}

nav button {
    margin: 5px;
    padding: 10px 15px;
    border: none;
    background: #e74c3c;
    color: white;
    cursor: pointer;
}

/* CARD */
.card {
    background: white;
    margin: 20px;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 0 10px gray;
}

/* INPUT */
input, select {
    padding: 10px;
    margin: 5px;
    width: 95%;
}

/* BUTTON */
.btn {
    background: green;
    color: white;
    padding: 10px;
    border: none;
}

/* ALERT */
.alert {
    display: none;
    background: red;
    color: white;
    padding: 15px;
    margin-top: 10px;
    animation: blink 1s infinite;
}

@keyframes blink {
    0% {opacity: 1;}
    50% {opacity: 0;}
    100% {opacity: 1;}
}

/* TABLE */
table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 10px;
    border: 1px solid #ccc;
    text-align: center;
}
</style>

</head>

<body>

<header>🩸 Smart Blood Bank System</header>

<nav>
<button onclick="show('dashboard')">Dashboard</button>
<button onclick="show('register')">Register</button>
<button onclick="show('donors')">Donors</button>
<button onclick="show('stock')">Stock</button>
<button onclick="show('alert')">Emergency</button>
</nav>

<!-- DASHBOARD -->
<div id="dashboard" class="card">
<h2>Dashboard</h2>
<p>Total Donors: <b id="count">0</b></p>
<p>Hospitals Connected: <b>25+</b></p>
</div>

<!-- REGISTER -->
<div id="register" class="card" style="display:none;">
<h2>Register Donor</h2>
<input id="name" placeholder="Name">
<input id="age" placeholder="Age">
<select id="blood">
<option>Select Blood</option>
<option>A+</option><option>B+</option><option>O+</option><option>AB+</option>
<option>A-</option><option>B-</option><option>O-</option><option>AB-</option>
</select>
<button class="btn" onclick="addDonor()">Add Donor</button>
</div>

<!-- DONORS -->
<div id="donors" class="card" style="display:none;">
<h2>Donor List</h2>
<table>
<thead>
<tr><th>Name</th><th>Age</th><th>Blood</th></tr>
</thead>
<tbody id="donorTable"></tbody>
</table>
</div>

<!-- STOCK -->
<div id="stock" class="card" style="display:none;">
<h2>Blood Stock</h2>
<input placeholder="Search Blood Group" onkeyup="searchBlood(this.value)">
<ul id="stockList"></ul>
</div>

<!-- ALERT -->
<div id="alert" class="card" style="display:none;">
<h2>Emergency Alert</h2>
<button onclick="alertMsg()">Send Alert</button>
<div class="alert" id="alertBox">🚨 Blood Required URGENTLY!</div>
</div>

<script>

let donors = [];
let stock = {
"A+":2,"B+":3,"O+":4,"AB+":1,
"A-":1,"B-":2,"O-":1,"AB-":0
};

function show(id){
["dashboard","register","donors","stock","alert"].forEach(x=>{
document.getElementById(x).style.display="none";
});
document.getElementById(id).style.display="block";

if(id=="stock") loadStock();
if(id=="donors") loadDonors();
}

function addDonor(){
let name=document.getElementById("name").value;
let age=document.getElementById("age").value;
let blood=document.getElementById("blood").value;

if(name==""||age==""||blood=="Select Blood"){
alert("Fill all fields");
return;
}

donors.push({name,age,blood});
stock[blood]++;

document.getElementById("count").innerText=donors.length;

alert("Donor Added");

document.getElementById("name").value="";
document.getElementById("age").value="";
}

function loadDonors(){
let table=document.getElementById("donorTable");
table.innerHTML="";
donors.forEach(d=>{
table.innerHTML+=`<tr><td>${d.name}</td><td>${d.age}</td><td>${d.blood}</td></tr>`;
});
}

function loadStock(){
let list=document.getElementById("stockList");
list.innerHTML="";
for(let b in stock){
list.innerHTML+=`<li>${b} : ${stock[b]} units</li>`;
}
}

function searchBlood(val){
let list=document.getElementById("stockList");
list.innerHTML="";
for(let b in stock){
if(b.includes(val.toUpperCase())){
list.innerHTML+=`<li>${b} : ${stock[b]} units</li>`;
}
}
}

function alertMsg(){
document.getElementById("alertBox").style.display="block";
}

</script>

</body>
</html>
/* Timeline filters: search, event/report/document type and year. */
(function(){
"use strict";var root=document.getElementById("timeline");if(!root)return;
var groups=Array.from(root.querySelectorAll(".tl-year")),items=Array.from(root.querySelectorAll(".tl-item"));
var query=document.getElementById("tl-q"),year=document.getElementById("tl-year"),chips=Array.from(document.querySelectorAll("#tl-type .chip")),count=document.getElementById("tl-count"),empty=document.getElementById("tl-empty");
var state={q:"",type:"",year:""};
if(year){Array.from(new Set(items.map(function(x){return x.dataset.year;}).filter(Boolean))).sort().reverse().forEach(function(y){var o=document.createElement("option");o.value=y;o.textContent=y;year.appendChild(o);});year.addEventListener("change",function(){state.year=year.value;apply();});}
function apply(){var terms=state.q.toLocaleLowerCase().split(/\s+/).filter(Boolean),shown=0;
items.forEach(function(it){var ok=(!state.type||it.dataset.type===state.type)&&(!state.year||it.dataset.year===state.year);if(ok&&terms.length){var hay=(it.dataset.search||"").toLocaleLowerCase();ok=terms.every(function(t){return hay.indexOf(t)>-1;});}it.classList.toggle("hidden",!ok);if(ok)shown++;});
groups.forEach(function(g){g.classList.toggle("hidden",g.querySelectorAll(".tl-item:not(.hidden)").length===0);});if(count)count.textContent="顯示 "+shown+" 項";if(empty)empty.classList.toggle("hidden",shown!==0);}
if(query)query.addEventListener("input",function(){state.q=query.value.trim();apply();});
chips.forEach(function(c){c.addEventListener("click",function(){var v=c.getAttribute("data-type");state.type=state.type===v?"":v;chips.forEach(function(x){x.setAttribute("aria-pressed",x.getAttribute("data-type")===state.type?"true":"false");});apply();});});apply();
})();
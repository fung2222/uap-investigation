/* Shared search/filter behaviour for report and general document archives. */
(function(){
"use strict";var input=document.getElementById("archive-search"),year=document.getElementById("archive-year"),publisher=document.getElementById("archive-publisher"),language=document.getElementById("archive-language"),cards=Array.from(document.querySelectorAll(".doc-acc")),count=document.getElementById("archive-count");
if(!input||!year||!publisher||!language||!count)return;
function populate(el,values){Array.from(new Set(values.filter(Boolean))).sort(function(a,b){return a.localeCompare(b,"zh-Hant");}).forEach(function(v){var o=document.createElement("option");o.value=v;o.textContent=v;el.appendChild(o);});}
populate(year,cards.map(function(c){return c.dataset.year;}));populate(publisher,cards.map(function(c){return c.dataset.publisher;}));populate(language,cards.map(function(c){return c.dataset.language;}));
function update(){var q=input.value.trim().toLocaleLowerCase(),y=year.value,p=publisher.value,l=language.value,shown=0;cards.forEach(function(c){var ok=(!q||c.textContent.toLocaleLowerCase().indexOf(q)>-1)&&(!y||c.dataset.year===y)&&(!p||c.dataset.publisher===p)&&(!l||c.dataset.language===l);c.hidden=!ok;if(ok)shown++;});count.textContent="顯示 "+shown+" / "+cards.length+" 項";}
[input,year,publisher,language].forEach(function(el){el.addEventListener(el===input?"input":"change",update);});update();
})();
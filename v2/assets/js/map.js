/* Interactive UAP event map; plotted positions remain approximate areas. */
(function(){
"use strict";
var svg=document.getElementById("map-svg");if(!svg)return;
var self=document.currentScript?document.currentScript.src:"";
var root=self.indexOf("assets/js/map.js")>-1?self.slice(0,self.indexOf("assets/js/map.js")):"";
var layer=document.getElementById("map-markers"),list=document.getElementById("map-list"),count=document.getElementById("map-count"),empty=document.getElementById("map-empty");
var controls={region:document.getElementById("map-region"),country:document.getElementById("map-country"),year:document.getElementById("map-year"),collection:document.getElementById("map-collection")};
var W=1000,H=500,ns="http://www.w3.org/2000/svg";
function px(lon){return((lon+180)/360)*W;}function py(lat){return((90-lat)/180)*H;}
function options(el,values){if(!el)return;Array.from(new Set(values.filter(Boolean))).sort(function(a,b){return a.localeCompare(b,"zh-Hant");}).forEach(function(v){var o=document.createElement("option");o.value=v;o.textContent=v;el.appendChild(o);});}
fetch(root+"data/events.json").then(function(r){if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}).then(function(events){
var located=events.filter(function(e){return e.location&&e.location.lat!=null&&e.location.lon!=null&&e.location.precision!=="unknown";});
options(controls.region,located.map(function(e){return e.location.region_label||e.location.region;}));
options(controls.country,located.map(function(e){return e.location.country;}));
options(controls.year,located.map(function(e){return String(e.date||"").slice(0,4);}));
var entries=[];
located.forEach(function(e){
var x=px(e.location.lon),y=py(e.location.lat),tries=0;
while(entries.some(function(p){return Math.hypot(p.xy[0]-x,p.xy[1]-y)<11;})&&tries<12){tries++;var a=tries*1.3,r=9+tries*2.5;x=px(e.location.lon)+Math.cos(a)*r;y=py(e.location.lat)+Math.sin(a)*r;}
var dot=document.createElementNS(ns,"circle");dot.setAttribute("cx",x.toFixed(1));dot.setAttribute("cy",y.toFixed(1));dot.setAttribute("r","5");dot.setAttribute("class","map-dot");dot.setAttribute("tabindex","0");dot.setAttribute("role","link");dot.setAttribute("aria-label",e.id+" "+e.title);
function open(){location.href=root+"cases/"+e.slug+".html";}dot.addEventListener("click",open);dot.addEventListener("keydown",function(ev){if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();open();}});
var tip=document.createElementNS(ns,"title");tip.textContent=e.id+" · "+e.title;dot.appendChild(tip);layer.appendChild(dot);
var ael=document.createElement("a");ael.href=root+"cases/"+e.slug+".html";var t=document.createElement("span");t.textContent=e.id+" · "+e.title;var place=document.createElement("span");place.className="place";place.textContent=(e.location.place||"")+" · "+(e.location.country||"");ael.appendChild(t);ael.appendChild(place);list.appendChild(ael);
entries.push({event:e,marker:dot,item:ael,xy:[x,y]});
});
var missing=events.length-located.length;
function apply(){var r=controls.region?controls.region.value:"",c=controls.country?controls.country.value:"",y=controls.year?controls.year.value:"",k=controls.collection?controls.collection.value:"",shown=0;
entries.forEach(function(entry){var e=entry.event,ok=(!r||(e.location.region_label||e.location.region)===r)&&(!c||e.location.country===c)&&(!y||String(e.date||"").slice(0,4)===y)&&(!k||(e.collections||[]).indexOf(k)>-1);entry.marker.style.display=ok?"":"none";entry.item.hidden=!ok;if(ok)shown++;});
if(count)count.textContent="顯示 "+shown+" / "+located.length+" 宗有區域座標事件；另有 "+missing+" 宗沒有可用座標。";if(empty)empty.classList.toggle("hidden",shown!==0);}
Object.keys(controls).forEach(function(k){if(controls[k])controls[k].addEventListener("change",apply);});apply();
}).catch(function(){if(list){var p=document.createElement("p");p.className="empty";p.textContent="無法載入事件資料（請檢查網絡連線後再試）。";list.appendChild(p);}});
})();
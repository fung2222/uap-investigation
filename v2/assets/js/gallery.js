(function(){
'use strict';
function init(){
  var links=document.querySelectorAll('.gallery-lightbox-trigger');
  if(!links.length||!('HTMLDialogElement' in window))return;
  var d=document.createElement('dialog');
  d.className='gallery-lightbox';
  d.setAttribute('aria-label','圖片放大檢視');
  d.innerHTML='<div class="gallery-lightbox__bar"><p class="gallery-lightbox__title"></p><button class="gallery-lightbox__close" type="button" aria-label="關閉圖片">×</button></div><figure class="gallery-lightbox__figure"><img class="gallery-lightbox__image" alt=""><figcaption class="gallery-lightbox__hint">按 Esc 或點擊背景關閉</figcaption></figure>';
  document.body.appendChild(d);
  var img=d.querySelector('img'),title=d.querySelector('.gallery-lightbox__title');
  function close(){if(d.open)d.close();img.removeAttribute('src');}
  d.querySelector('button').addEventListener('click',close);
  d.addEventListener('click',function(e){if(e.target===d)close();});
  d.addEventListener('close',function(){img.removeAttribute('src');});
  links.forEach(function(a){
    a.addEventListener('click',function(e){
      if(e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
      e.preventDefault();
      var thumb=a.querySelector('img');
      img.src=a.href;img.alt=thumb?thumb.alt:'';
      title.textContent=a.getAttribute('data-lightbox-title')||img.alt||'圖片';
      if(d.showModal)d.showModal();else window.location.href=a.href;
    });
  });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
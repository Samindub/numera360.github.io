(function(){
  var dial=document.getElementById('dial'); if(!dial) return;
  var segs=[].slice.call(dial.querySelectorAll('.seg'));
  var n=document.getElementById('dial-name'),d=document.getElementById('dial-desc'),l=document.getElementById('dial-link');
  function pick(s,focus){
    segs.forEach(function(x){x.setAttribute('aria-selected',x===s);x.tabIndex=x===s?0:-1});
    n.textContent=s.dataset.name;d.textContent=s.dataset.desc;l.href=s.dataset.href;
    if(focus)s.focus();
  }
  segs.forEach(function(s,i){
    s.addEventListener('click',function(){pick(s)});
    s.addEventListener('keydown',function(e){
      var k=e.key,j=null;
      if(k==='ArrowRight'||k==='ArrowDown')j=(i+1)%segs.length;
      else if(k==='ArrowLeft'||k==='ArrowUp')j=(i+segs.length-1)%segs.length;
      else if(k==='Enter'||k===' '){pick(s);e.preventDefault();return}
      if(j!==null){pick(segs[j],true);e.preventDefault()}
    });
  });
  var t=setInterval(function(){
    var i=segs.findIndex(function(x){return x.getAttribute('aria-selected')==='true'});
    pick(segs[(i+1)%segs.length]);
  },4500);
  var stop=function(){clearInterval(t)};
  dial.addEventListener('pointerdown',stop);dial.addEventListener('focusin',stop);
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)stop();
})();

(function(){
  var topics=[].slice.call(document.querySelectorAll('.topic')),chips=[].slice.call(document.querySelectorAll('.chip')),
      q=document.getElementById('q'),off=document.getElementById('official'),count=document.getElementById('count'),f='all';
  function run(){
    var term=(q.value||'').toLowerCase().trim(),shown=0;
    topics.forEach(function(t){
      var any=false;
      if(f!=='all'&&t.dataset.auth!==f){t.hidden=true;return}
      [].forEach.call(t.querySelectorAll('.upd'),function(u){
        var ok=(!off.checked||u.dataset.kind==='official')&&(!term||(t.querySelector('summary span').textContent+' '+u.textContent).toLowerCase().indexOf(term)>-1);
        u.hidden=!ok;if(ok){any=true;shown++}
      });
      t.hidden=!any;
      if(term&&any)t.open=true;
    });
    count.textContent=shown+' updates shown';
  }
  chips.forEach(function(c){c.addEventListener('click',function(){chips.forEach(function(x){x.classList.remove('on')});c.classList.add('on');f=c.dataset.f;run()})});
  q.addEventListener('input',run);off.addEventListener('change',run);run();
})();

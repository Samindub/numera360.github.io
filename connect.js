(function(){
  var WA='94717071829',MAIL='hello@numera360.com';
  // floating WhatsApp button on every page
  if(!document.querySelector('.wa-float')){
    var a=document.createElement('a');
    a.className='wa-float';a.href='https://wa.me/'+WA+'?text='+encodeURIComponent('Hi Numera 360, I would like to ask about your services.');
    a.target='_blank';a.rel='noopener';a.setAttribute('aria-label','Chat with Numera 360 on WhatsApp');
    a.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a9 9 0 0 0-7.7 13.6L3 21l4.5-1.2A9 9 0 1 0 12 3zm0 1.7a7.3 7.3 0 1 1-3.7 13.6l-.3-.2-2.4.6.6-2.3-.2-.3A7.3 7.3 0 0 1 12 4.7zm-2.6 3.6c-.2 0-.5.1-.7.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.2 2.4.9 2.9.7 3.4.7s1.7-.7 1.9-1.4c.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3l-1.9-.9c-.3-.1-.5-.1-.7.1l-.9 1.1c-.2.2-.3.2-.6.1-.3-.1-1.2-.4-2.3-1.4-.8-.7-1.4-1.7-1.6-2-.2-.3 0-.4.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.1c-.2-.5-.4-.5-.6-.5z"/></svg><span>WhatsApp</span>';
    document.body.appendChild(a);
  }
  // quotation form
  var f=document.getElementById('quote'); if(!f) return;
  var err=document.getElementById('q-error');
  function val(n){return (f.elements[n].value||'').trim()}
  function build(){
    var L=['Hi Numera 360, I would like a quotation.','','Name: '+val('name')];
    if(val('company'))L.push('Company: '+val('company'));
    if(val('phone'))L.push('Phone: '+val('phone'));
    if(val('email'))L.push('Email: '+val('email'));
    if(val('country'))L.push('Country: '+val('country'));
    if(val('industry'))L.push('Industry: '+val('industry'));
    if(val('service'))L.push('Required service: '+val('service'));
    if(val('message'))L.push('','Details: '+val('message'));
    return L.join('\n');
  }
  function ok(ch){
    err.hidden=true;
    if(!val('name')){err.textContent='Enter your name so we know who to reply to.';err.hidden=false;f.elements.name.focus();return false}
    if(ch==='email'&&!val('email')){err.textContent='Enter your email address to send by email.';err.hidden=false;f.elements.email.focus();return false}
    if(ch==='whatsapp'&&!val('phone')&&!val('email')){err.textContent='Add a phone number or email so we can reply.';err.hidden=false;f.elements.phone.focus();return false}
    return true;
  }
  f.addEventListener('click',function(e){
    var b=e.target.closest('[data-send]'); if(!b) return;
    var ch=b.dataset.send; if(!ok(ch)) return;
    var text=build();
    if(ch==='whatsapp') window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(text),'_blank','noopener');
    else window.location.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Quotation request from '+val('name'))+'&body='+encodeURIComponent(text);
  });
})();
(function(){
  var dds=document.querySelectorAll('.nav-dd');if(!dds.length)return;
  dds.forEach(function(dd){var b=dd.querySelector('.dd-btn');
    b.addEventListener('click',function(){var o=dd.classList.toggle('open');b.setAttribute('aria-expanded',o)});});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){dds.forEach(function(dd){dd.classList.remove('open');dd.querySelector('.dd-btn').setAttribute('aria-expanded','false')})}});
})();
/* gentle reveal on scroll (once, respects reduced motion) */
(function(){
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var els=document.querySelectorAll('.hub-card,.tool,.rs-head,.svc-row,.home-deadlines,.cat-card,.art-card,.why-card,.ind-tile,.svc-block,.list-card,.expert-card,.markets,.flow');
  if(!els.length)return;
  document.documentElement.classList.add('js-reveal');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(el,i){el.style.setProperty('--d',(i%3)*70+'ms');el.classList.add('rv');if(el.classList.contains('flow'))[].forEach.call(el.children,function(li,k){li.style.setProperty('--k',k)});io.observe(el)});
})();

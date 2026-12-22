(function(){
  var $=function(i){return document.getElementById(i)};
  var form=$('dg-form'),prev=$('preview'),itemsEl=$('items'),logo='';
  var KEY='n360_docgen_supplier';
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function type(){return form.elements.type.value}
  function addItem(d,q,p){
    var r=document.createElement('div');r.className='item';
    r.innerHTML='<div><label>Description</label><input class="i-d" value="'+esc(d||'')+'" /></div><div><label>Qty</label><input class="i-q" type="number" min="0" step="any" value="'+(q==null?1:q)+'" /></div><div><label>Unit price</label><input class="i-p" type="number" min="0" step="any" value="'+(p==null?'':p)+'" /></div><button type="button" class="rm" aria-label="Remove item">×</button>';
    r.querySelector('.rm').onclick=function(){r.remove();render()};
    itemsEl.appendChild(r);
  }
  function money(n){var c=$('f-cur').value;try{return new Intl.NumberFormat('en-LK',{style:'currency',currency:c}).format(n||0)}catch(e){return c+' '+(n||0).toFixed(2)}}
  function lines(){return [].map.call(itemsEl.querySelectorAll('.item'),function(r){return {d:r.querySelector('.i-d').value,q:+r.querySelector('.i-q').value||0,p:+r.querySelector('.i-p').value||0}}).filter(function(x){return x.d||x.p})}
  function render(){
    var t=type(),tax=t==='tax',quote=t==='quote';
    var title=tax?'TAX INVOICE':quote?'QUOTATION':'INVOICE';
    $('w-vat').style.display=$('w-svat').style.display=$('w-vatno').style.display=$('w-cvat').style.display=tax?'':'none';
    $('l-due').textContent=quote?'Valid until':'Due date';
    var L=lines(),sub=0;L.forEach(function(x){sub+=x.q*x.p});
    var disc=Math.min(+$('f-disc').value||0,sub),net=sub-disc,rate=(tax?(+$('f-vat').value||0):0)/100,svat=tax&&$('f-svat').checked,vat=net*rate,tot=net+vat;
    var cols=tax?'<th>Description</th><th class="r">Qty</th><th class="r">Unit price</th><th class="r">Value excl. VAT</th>':'<th>Description</th><th class="r">Qty</th><th class="r">Unit price</th><th class="r">Amount</th>';
    var rows=L.map(function(x){return '<tr><td>'+esc(x.d)+'</td><td class="r">'+x.q+'</td><td class="r">'+money(x.p)+'</td><td class="r">'+money(x.q*x.p)+'</td></tr>'}).join('')||'<tr><td colspan="4" style="color:#8896a6">Add items to see them here</td></tr>';
    var s=['<div class="top"><div class="sup">'+(logo?'<img src="'+logo+'" alt="" />':'')+'<strong>'+esc($('s-name').value||'Your business name')+'</strong>\n'+esc($('s-addr').value)+(($('s-phone').value||$('s-email').value)?'\n'+esc([$('s-phone').value,$('s-email').value].filter(Boolean).join('  |  ')):'')+($('s-tin').value?'\nTIN: '+esc($('s-tin').value):'')+(tax&&$('s-vatno').value?'\nVAT Reg. No: '+esc($('s-vatno').value):'')+'</div>',
      '<div class="meta2"><h2>'+title+'</h2>No: '+esc($('f-no').value)+'<br/>Date: '+esc($('f-date').value)+(quote?(($('f-due').value)?'<br/>Valid until: '+esc($('f-due').value):''):(($('f-due').value)?'<br/>Due: '+esc($('f-due').value):''))+(svat?'<br/><strong>SVAT supply</strong>':'')+'</div></div>',
      '<div class="parties"><div><h4>'+(quote?'Prepared for':'Bill to')+'</h4>'+esc($('c-name').value||'Customer name')+'\n'+esc($('c-addr').value)+($('c-tin').value?'\nTIN: '+esc($('c-tin').value):'')+(tax&&$('c-vatno').value?'\nVAT No: '+esc($('c-vatno').value):'')+'</div></div>',
      '<table><thead><tr>'+cols+'</tr></thead><tbody>'+rows+'</tbody></table>',
      '<div class="tot"><div><span>Subtotal</span><span>'+money(sub)+'</span></div>'+(disc?'<div><span>Discount</span><span>-'+money(disc)+'</span></div>':'')+(tax?'<div><span>Value excl. VAT</span><span>'+money(net)+'</span></div><div><span>VAT @ '+(rate*100)+'%</span><span>'+money(vat)+'</span></div>':'')+'<div class="g"><span>Total'+(tax?' incl. VAT':'')+'</span><span>'+money(tot)+'</span></div></div>',
      ($('n-bank').value?'<div class="foot"><strong>Payment details</strong>\n'+esc($('n-bank').value)+'</div>':''),
      ($('n-notes').value?'<div class="foot"><strong>'+(quote?'Terms':'Notes')+'</strong>\n'+esc($('n-notes').value)+'</div>':''),
      '<div class="sig"><span>'+(quote?'Prepared by':'Authorised signature')+'</span>'+(quote?'<span>Customer acceptance</span>':'')+'</div>'].join('');
    prev.innerHTML=s;
    $('legal').textContent=tax?'A VAT tax invoice must carry the supplier TIN and VAT registration number, a serial number, the date, the customer details, a description, the value, and the VAT charged. Check the current requirements with your accountant or the IRD.':quote?'A quotation is an offer and not a tax invoice. Issue a tax invoice when you supply the goods or services.':'Use a tax invoice instead if you are registered for VAT.';
    $('f-no').placeholder=tax?'TI-0001':quote?'QT-0001':'INV-0001';
  }
  function save(){
    try{
      if($('s-remember').checked)localStorage.setItem(KEY,JSON.stringify({n:$('s-name').value,a:$('s-addr').value,p:$('s-phone').value,e:$('s-email').value,t:$('s-tin').value,v:$('s-vatno').value,b:$('n-bank').value,l:logo}));
      else localStorage.removeItem(KEY);
    }catch(e){}
  }
  function load(){
    try{var d=JSON.parse(localStorage.getItem(KEY)||'null');if(d){$('s-name').value=d.n||'';$('s-addr').value=d.a||'';$('s-phone').value=d.p||'';$('s-email').value=d.e||'';$('s-tin').value=d.t||'';$('s-vatno').value=d.v||'';$('n-bank').value=d.b||'';logo=d.l||'';$('s-remember').checked=true}}catch(e){}
  }
  var today=new Date().toISOString().slice(0,10);$('f-date').value=today;
  load();addItem('',1,'');addItem('',1,'');
  $('add').onclick=function(){addItem();render()};
  form.addEventListener('input',function(){save();render()});
  form.addEventListener('change',function(e){
    if(e.target.name==='type'){var t=type();var n=$('f-no');if(/^(INV|TI|QT)-/.test(n.value))n.value=(t==='tax'?'TI':t==='quote'?'QT':'INV')+'-0001'}
    save();render();
  });
  $('s-logo').addEventListener('change',function(){var f=this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){logo=r.result;save();render()};r.readAsDataURL(f)});
  $('print').onclick=function(){window.print()};
  $('reset').onclick=function(){form.reset();itemsEl.innerHTML='';logo='';addItem('',1,'');addItem('',1,'');$('f-date').value=today;try{localStorage.removeItem(KEY)}catch(e){}render()};
  render();
})();

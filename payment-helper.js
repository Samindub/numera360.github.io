(function(){
  var out=document.getElementById('ph-out');if(!out)return;
  var MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
  var T={
    'apit':{n:'APIT',code:'03',kind:'wh',due:15,bank:"Bank of Ceylon, or online (OTPP)"},
    'wht-int':{n:'AIT/WHT on interest',code:'43',kind:'wh',due:15,bank:"People's Bank, or online (OTPP)"},
    'wht-fee':{n:'AIT/WHT on fees and other payments',code:'44',kind:'wh',due:15,bank:"People's Bank, or online (OTPP)"},
    'vat':{n:'VAT',code:'70',kind:'vat',due:20,bank:"Bank of Ceylon, or online (OTPP)"},
    'vatfs':{n:'VAT on financial services',code:'75',kind:'wh',due:20,bank:"Bank of Ceylon, or online (OTPP)"},
    'sscl':{n:'SSCL',code:'32',kind:'sscl',due:20,bank:"Online (OTPP), or the bank named in the IRD notice"}
  };
  var tax=document.getElementById('ph-tax'),ms=document.getElementById('ph-m'),ys=document.getElementById('ph-y');
  var now=new Date(),pm=new Date(now.getFullYear(),now.getMonth()-1,1);
  MON.forEach(function(m,i){var o=document.createElement('option');o.value=i+1;o.textContent=m;ms.appendChild(o)});
  for(var y=now.getFullYear()+1;y>=2024;y--){var o=document.createElement('option');o.value=y;o.textContent=y;ys.appendChild(o)}
  ms.value=pm.getMonth()+1;ys.value=pm.getFullYear();
  function p2(n){return (n<10?'0':'')+n}
  function render(){
    var t=T[tax.value],m=+ms.value,y=+ys.value,yy=p2(y%100),q=Math.ceil(m/3),mq=((m-1)%3)+1,code,ret='',note='';
    if(t.kind==='wh'){code=yy+p2(m)+'0'}
    else if(t.kind==='vat'){code=yy+q+mq+'0';ret=yy+q+mq}
    else{code=yy+q+'0'+mq;note='<p class="tc-note">The SSCL pattern is taken from two IRD examples only. Confirm it in the current IRD notice before you pay.</p>'}
    var due=new Date(y,m-1+1,t.due);
    var dd=due.getDate()+' '+MON[due.getMonth()]+' '+due.getFullYear();
    var rows=[['Tax type code',t.code],['Payment period code',code]];
    if(ret)rows.push(['VAT return period code',ret]);
    rows.push(['Payment category','S'],['Tax period',MON[m-1]+' '+y],['Pay by',dd],['Where to pay',t.bank]);
    out.innerHTML='<h2>'+t.n+', '+MON[m-1]+' '+y+'</h2><table class="tc-table"><tbody>'+rows.map(function(r){return '<tr><th scope="row">'+r[0]+'</th><td><strong>'+r[1]+'</strong></td></tr>'}).join('')+'</tbody></table>'+note+'<p class="tc-note">Pay on or before the due date. If it falls on a weekend or holiday, pay earlier. A bank draft or pay order that clears after the due date counts as late.</p>';
  }
  [tax,ms,ys].forEach(function(e){e.addEventListener('change',render)});render();
})();

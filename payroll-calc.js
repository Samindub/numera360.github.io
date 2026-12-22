(function(){
  var out=document.getElementById('pc-out');if(!out)return;
  var Y={
    '2026/27':{r:1800000,s:[[1000000,.06],[500000,.18],[500000,.24],[500000,.30],[Infinity,.36]]},
    '2025/26':{r:1800000,s:[[1000000,.06],[500000,.18],[500000,.24],[500000,.30],[Infinity,.36]]},
    '2024/25':{r:1200000,s:[[500000,.06],[500000,.12],[500000,.18],[500000,.24],[500000,.30],[Infinity,.36]]}
  };
  function f(n){return 'Rs. '+Math.round(n).toLocaleString('en-US')}
  function tax(a,yr){var c=Y[yr],t=Math.max(0,a-c.r);var tot=0;c.s.forEach(function(s){var x=Math.min(t,s[0]);tot+=x*s[1];t-=x});return tot}
  var $=function(i){return document.getElementById(i)};
  var tabs=document.querySelectorAll('.tabs .chip'),panes=document.querySelectorAll('[data-p]'),cur='pay';
  tabs.forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.t;tabs.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});panes.forEach(function(p){p.hidden=p.dataset.p!==cur});render()})});
  function row(a,b,s){return '<tr'+(s?' class="tot"':'')+'><th scope="row">'+a+'</th><td>'+b+'</td></tr>'}
  function render(){
    if(cur==='pay'){
      var e=+$('p-basic').value||0,o=+$('p-other').value||0,yr=$('p-year').value;
      if(!e){out.innerHTML='<p class="hint">Enter the total monthly earnings to see the result.</p>';return}
      var apit=tax(e*12,yr)/12,epfE=e*.08,epfR=e*.12,etf=e*.03,net=e-apit-epfE-o;
      out.innerHTML='<h2>Monthly result</h2><table class="tc-table"><tbody>'+row('Total earnings',f(e))+row('APIT (tax) deducted',f(apit))+row('EPF, employee 8%',f(epfE))+(o?row('Other deductions',f(o)):'')+row('Net pay',f(net),1)+'</tbody></table><h2>Employer cost</h2><table class="tc-table"><tbody>'+row('EPF, employer 12%',f(epfR))+row('ETF, employer 3%',f(etf))+row('Total cost to employer',f(e+epfR+etf),1)+'</tbody></table><p class="tc-note">Total EPF to remit: '+f(epfE+epfR)+' by the last working day of next month. APIT is due by the 15th and ETF by month end. Year of assessment '+yr+', annual tax-free amount '+f(Y[yr].r)+'.</p>';
    }else{
      var w=+$('g-wage').value||0,yrs=+$('g-years').value||0,n=+$('g-emp').value||0,d=$('g-type').value==='d';
      $('g-wl').textContent=d?'Daily wage (LKR)':'Last drawn monthly wage (LKR)';
      if(!w||!yrs){out.innerHTML='<p class="hint">Enter the wage and completed years of service.</p>';return}
      if(yrs<5||n<15){out.innerHTML='<p class="tc-note">No statutory gratuity is payable unless the worker has completed 5 years of service and the employer had 15 or more workmen in the last 12 months. Check your contract, as some employers pay more.</p>';return}
      var g=d?w*14*yrs:w/2*yrs;
      out.innerHTML='<h2>Gratuity</h2><table class="tc-table"><tbody>'+row('Basis',d?'14 days wage for each year':'Half a month wage for each year')+row('Completed years',yrs)+row('Gratuity',f(g),1)+'</tbody></table><p class="tc-note">Payable within 30 days after service ends.</p>';
    }
  }
  document.querySelectorAll('#pc-form input,#pc-form select').forEach(function(e){e.addEventListener('input',render)});render();
})();

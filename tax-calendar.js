(function(){
  var out=document.getElementById('upcoming');if(!out)return;
  var MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
  var DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  var today=new Date();today=new Date(today.getFullYear(),today.getMonth(),today.getDate());
  function lastDay(y,m){return new Date(y,m+1,0).getDate()}
  function lastWorking(y,m){var d=new Date(y,m,lastDay(y,m));while(d.getDay()===0||d.getDay()===6)d.setDate(d.getDate()-1);return d}
  // monthly: due in month M for the period M-1
  var monthly=[
    ['APIT, AIT and WHT','Tax withheld in %P',function(y,m){return new Date(y,m,15)}],
    ['VAT payment','VAT for %P',function(y,m){return new Date(y,m,20)}],
    ['VAT on financial services','VAT on financial services for %P',function(y,m){return new Date(y,m,20)}],
    ['SSCL','SSCL for %P',function(y,m){return new Date(y,m,20)}],
    ['VAT return','VAT return for %P',function(y,m){return new Date(y,m,lastDay(y,m))}],
    ['ETF','ETF for %P',function(y,m){return new Date(y,m,lastDay(y,m))}],
    ['EPF','EPF for %P',function(y,m){return lastWorking(y,m)}]
  ];
  var list=[];
  for(var k=0;k<3;k++){
    var base=new Date(today.getFullYear(),today.getMonth()+k,1),y=base.getFullYear(),m=base.getMonth(),pm=(m+11)%12;
    monthly.forEach(function(r){list.push({d:r[2](y,m),n:r[0],t:r[1].replace('%P',MON[pm]+' '+(m===0?y-1:y))})});
  }
  // yearly
  [[7,15,'Income tax instalment','Quarterly instalment'],[10,15,'Income tax instalment','Quarterly instalment'],[1,15,'Income tax instalment','Quarterly instalment'],[4,15,'Income tax instalment','Quarterly instalment'],[8,30,'Balance income tax','Final payment for the year of assessment ended 31 March'],[10,30,'Income tax return','Return for the year of assessment ended 31 March']].forEach(function(r){
    [today.getFullYear(),today.getFullYear()+1].forEach(function(y){list.push({d:new Date(y,r[0]===8?8:r[0],r[1]),n:r[2],t:r[3]})});
  });
  // month index fix: 7=Aug,10=Nov,1=Feb,4=May,8=Sep,10=Nov (Nov return)
  list=list.filter(function(x){return x.d>=today}).sort(function(a,b){return a.d-b.d||a.n.localeCompare(b.n)});
  var seen={};list=list.filter(function(x){var key=x.d.getTime()+x.n;if(seen[key])return false;seen[key]=1;return true}).slice(0,+(out.getAttribute('data-limit')||10));
  out.innerHTML=list.map(function(x){
    var diff=Math.round((x.d-today)/864e5),w=diff===0?'Today':diff===1?'Tomorrow':'In '+diff+' days';
    var wk=(x.d.getDay()===0||x.d.getDay()===6)?'<div class="wk">Falls on a '+DAY[x.d.getDay()]+', so pay before this date</div>':'';
    return '<li><div class="d">'+x.d.getDate()+' '+MON[x.d.getMonth()].slice(0,3)+' '+x.d.getFullYear()+'<div class="w '+(diff<=7?'soon':'')+'">'+w+'</div></div><div><strong>'+x.n+'</strong><div class="w">'+x.t+'</div>'+wk+'</div><div></div></li>';
  }).join('');
})();

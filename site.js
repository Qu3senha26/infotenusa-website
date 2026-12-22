(function(){
var y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();
function wa(t){window.open('https://wa.me/14752069136?text='+encodeURIComponent(t),'_blank');}
var q=document.getElementById('quote');
if(q)q.addEventListener('submit',function(e){
  e.preventDefault();var f=e.target,n=document.getElementById('qnote');
  var pt=document.documentElement.lang==='pt';
  if(!f.name.value.trim()||!f.phone.value.trim()){n.textContent=pt?'Coloque seu nome e telefone para podermos falar com você.':'Please add your name and phone so we can reach you.';n.style.color='#c0392b';return;}
  wa(pt?('Olá InfoTen! Gostaria de um orçamento grátis.\nNome: '+f.name.value+'\nTelefone: '+f.phone.value+'\nCidade: '+f.town.value+'\nServiço: '+f.service.value+' ('+f.type.value+')\nDetalhes: '+f.msg.value+'\nPágina: '+location.pathname)
       :('Hi InfoTen! I would like a free estimate.\nName: '+f.name.value+'\nPhone: '+f.phone.value+'\nTown: '+f.town.value+'\nService: '+f.service.value+' ('+f.type.value+')\nDetails: '+f.msg.value+'\nPage: '+location.pathname));
});
})();

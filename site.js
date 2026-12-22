(function(){
var y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();
function wa(t){window.open('https://wa.me/14752069136?text='+encodeURIComponent(t),'_blank');}
var q=document.getElementById('quote');
if(q)q.addEventListener('submit',function(e){
  e.preventDefault();var f=e.target,n=document.getElementById('qnote');
  if(!f.name.value.trim()||!f.phone.value.trim()){n.textContent='Please add your name and phone so we can reach you.';n.style.color='#c0392b';return;}
  wa('Hi InfoTen! I would like a free estimate.\nName: '+f.name.value+'\nPhone: '+f.phone.value+'\nTown: '+f.town.value+'\nService: '+f.service.value+' ('+f.type.value+')\nDetails: '+f.msg.value+'\nPage: '+location.pathname);
});
})();

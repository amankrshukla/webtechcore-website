// Shared background + logo markup + ambient motion. Call K.ambient(t, duration) in render().
(function(){
  const LOGO = '<div class="tile"><svg width="64" height="64" viewBox="0 0 30 30" fill="none"><rect x="9" y="5" width="6" height="20" rx="1.5" fill="#3B1C6C"/><path d="M15 12.5 L26 4 L20.5 14.5 Z" fill="#7046B6"/><path d="M15 17.5 L26 26 L20.5 14.5 Z" fill="#A272F5"/></svg></div><div class="word">KRYVEX <span>MEDIA</span></div>';
  document.body.insertAdjacentHTML('afterbegin','<div id="bg"></div><div id="o1" class="orb"></div><div id="o2" class="orb"></div><div id="grid"></div>');
  document.body.insertAdjacentHTML('beforeend','<div id="bar"></div>');
  document.querySelectorAll('.logo').forEach(e=>e.innerHTML=LOGO);
  K.ambient=(t,d)=>{const {set,lerp}=K;
    set('#o1',{left:`${lerp(-200,420,(Math.sin(t*.25)+1)/2)}px`,top:`${lerp(-150,900,(Math.cos(t*.18)+1)/2)}px`});
    set('#o2',{left:`${lerp(600,100,(Math.sin(t*.21+1)+1)/2)}px`,top:`${lerp(1300,700,(Math.cos(t*.3)+1)/2)}px`});
    set('#grid',{transform:`translateY(${(t*14)%72}px)`});
    set('#bar',{transform:`scaleX(${t/d})`});};
  K.rise=(el,t,at,dist=60,dur=.7)=>{const k=K.p(t,at,dur);K.set(el,{opacity:k,transform:`translateY(${(1-k)*dist}px)`});};
})();

/* Gloss Productions website: small vanilla behaviors, no libraries. */
(function(){
  var d=document, reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  d.documentElement.classList.add('js');

  /* Local preview only: when opened straight from a folder, point folder links at their index.html */
  if(location.protocol==='file:'){
    d.querySelectorAll('a[href]').forEach(function(a){
      var h=a.getAttribute('href'); if(/^(mailto:|https?:|#)/.test(h)) return;
      var parts=h.split('#'); if(parts[0]==='' || /\/$/.test(parts[0])) a.setAttribute('href',parts[0]+'index.html'+(parts[1]?'#'+parts[1]:''));
    });
  }

  /* Header turns solid after the first screen of scroll */
  var hdr=d.querySelector('.hdr');
  function onScroll(){ if(hdr) hdr.classList.toggle('solid', window.scrollY>40 || hdr.hasAttribute('data-solid')); }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  /* Mobile menu */
  var menu=d.querySelector('.menu');
  d.querySelectorAll('[data-menu]').forEach(function(b){
    b.addEventListener('click',function(){
      var open=!menu.classList.contains('open');
      menu.classList.toggle('open',open);
      d.body.style.overflow=open?'hidden':'';
    });
  });

  /* Fade in on scroll */
  var rv=d.querySelectorAll('.rv');
  if('IntersectionObserver' in window && !reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
    rv.forEach(function(el){io.observe(el)});
  } else rv.forEach(function(el){el.classList.add('in')});

  /* Home hero: slow crossfade through one plate per film */
  var hero=d.querySelector('.hero[data-cycle]');
  if(hero){
    var plates=hero.querySelectorAll('.plate'), ticks=hero.querySelectorAll('.ticks button'),
        t=hero.querySelector('.now .t'), g=hero.querySelector('.now .g'), i=0, timer;
    function show(n){
      plates[i].classList.remove('on'); ticks[i].removeAttribute('aria-current');
      i=(n+plates.length)%plates.length;
      plates[i].classList.add('on'); ticks[i].setAttribute('aria-current','true');
      t.style.opacity=0;
      setTimeout(function(){t.textContent=plates[i].dataset.title; g.textContent=plates[i].dataset.genre; t.style.opacity=1;},350);
    }
    function start(){ clearInterval(timer); if(!reduce) timer=setInterval(function(){show(i+1)},7000); }
    ticks.forEach(function(b,n){b.addEventListener('click',function(){show(n);start();})});
    start();
  }

  /* Vimeo: poster first, player loads on click */
  function wireVid(v){
    var b=v.querySelector('button');
    b.addEventListener('click',function(){
      var f=d.createElement('iframe');
      f.src='https://player.vimeo.com/video/'+v.dataset.vimeo+'?autoplay=1&color=c69a35&title=0&byline=0&portrait=0&dnt=1';
      f.allow='autoplay; fullscreen; picture-in-picture';
      f.allowFullscreen=true;
      f.title=v.dataset.title||'Video';
      v.appendChild(f); b.remove();
    });
  }
  d.querySelectorAll('.vid[data-vimeo]').forEach(wireVid);

  /* Featured audiovisual pitches: tabs swap the film in the one player */
  d.querySelectorAll('.feat').forEach(function(f){
    var tabs=f.querySelectorAll('.tabs button');
    tabs.forEach(function(t){t.addEventListener('click',function(){
      tabs.forEach(function(x){x.removeAttribute('aria-selected')}); t.setAttribute('aria-selected','true');
      var old=f.querySelector('.vid'), v=d.createElement('div');
      v.className='vid'; v.dataset.vimeo=t.dataset.vimeo; v.dataset.title=t.dataset.title+', Audiovisual pitch';
      v.innerHTML='<button aria-label="Play '+t.dataset.title+', Audiovisual pitch"><img src="'+t.dataset.poster+'" alt=""><span class="play"><span class="ring"></span><span><b>Audiovisual pitch</b><small class="caption"></small></span></span></button>';
      v.querySelector('small').textContent=t.dataset.title;
      old.replaceWith(v); wireVid(v);
    })});
  });

  /* Carousels: native scroll-snap with arrows, count and progress */
  d.querySelectorAll('.car').forEach(function(c){
    var tr=c.querySelector('.track'), items=tr.children, prev=c.querySelector('[data-prev]'), next=c.querySelector('[data-next]'),
        cur=c.querySelector('.count b'), bar=c.querySelector('.bar i');
    function idx(){
      var x=tr.scrollLeft, best=0, bd=1e9;
      for(var k=0;k<items.length;k++){var dd=Math.abs(items[k].offsetLeft-tr.offsetLeft-x); if(dd<bd){bd=dd;best=k;}}
      return best;
    }
    function upd(){
      var k=idx(), max=tr.scrollWidth-tr.clientWidth;
      if(cur) cur.textContent=String(k+1).padStart(2,'0');
      if(prev) prev.disabled=tr.scrollLeft<4;
      if(next) next.disabled=tr.scrollLeft>max-4;
      if(bar){var w=Math.max(tr.clientWidth/tr.scrollWidth,.06); bar.style.width=(w*100)+'%'; bar.style.left=(max>0?tr.scrollLeft/max*(1-w)*100:0)+'%';}
    }
    function go(dir){var k=Math.min(Math.max(idx()+dir,0),items.length-1); tr.scrollTo({left:items[k].offsetLeft-tr.offsetLeft,behavior:reduce?'auto':'smooth'});}
    if(prev) prev.addEventListener('click',function(){go(-1)});
    if(next) next.addEventListener('click',function(){go(1)});
    tr.setAttribute('tabindex','0');
    tr.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();go(1)} if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}});
    tr.addEventListener('scroll',function(){window.requestAnimationFrame(upd)},{passive:true});
    window.addEventListener('resize',upd); upd();
  });

  /* Lightbox: any [data-full] image opens large, grouped by its gallery */
  var lb=d.querySelector('.lb');
  if(lb){
    var lim=lb.querySelector('img'), lcap=lb.querySelector('.cap'), lcount=lb.querySelector('.count'), group=[], gi=0, opener=null;
    function render(){
      var b=group[gi]; lim.style.opacity=0;
      var im=new Image(); im.onload=function(){lim.src=b.dataset.full; lim.alt=b.dataset.alt||''; lim.style.opacity=1;}; im.src=b.dataset.full;
      lcap.textContent=b.dataset.alt||''; lcount.textContent=(gi+1)+' / '+group.length;
    }
    function open(b){
      var gname=b.dataset.group; group=Array.prototype.slice.call(d.querySelectorAll('[data-full][data-group="'+gname+'"]'));
      gi=group.indexOf(b); opener=b; render(); lb.classList.add('open'); d.body.style.overflow='hidden'; lb.querySelector('[data-lb-close]').focus();
    }
    function close(){lb.classList.remove('open'); d.body.style.overflow=''; if(opener) opener.focus();}
    function step(n){gi=(gi+n+group.length)%group.length; render();}
    d.querySelectorAll('[data-full]').forEach(function(b){b.addEventListener('click',function(){open(b)})});
    lb.querySelector('[data-lb-close]').addEventListener('click',close);
    lb.querySelector('[data-lb-prev]').addEventListener('click',function(){step(-1)});
    lb.querySelector('[data-lb-next]').addEventListener('click',function(){step(1)});
    lb.querySelector('.stage').addEventListener('click',function(e){if(e.target===e.currentTarget)close()});
    d.addEventListener('keydown',function(e){
      if(!lb.classList.contains('open'))return;
      if(e.key==='Escape')close(); if(e.key==='ArrowRight')step(1); if(e.key==='ArrowLeft')step(-1);
    });
  }

  /* Film page: highlight the current section in the chapter navigation */
  var links=d.querySelectorAll('.subnav a[href^="#"]');
  if(links.length && 'IntersectionObserver' in window){
    var map={}; links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
    var so=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){links.forEach(function(a){a.classList.remove('on')}); var a=map[e.target.id]; if(a){a.classList.add('on'); var w=a.parentNode; w.scrollTo({left:a.offsetLeft-w.clientWidth/2+a.offsetWidth/2,behavior:'smooth'});}}
    })},{rootMargin:'-45% 0px -50% 0px'});
    Object.keys(map).forEach(function(id){var el=d.getElementById(id); if(el) so.observe(el)});
  }
})();

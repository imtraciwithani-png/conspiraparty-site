document.querySelector('.menu-btn')?.addEventListener('click',e=>{const n=document.querySelector('nav.main');n.classList.toggle('open');e.currentTarget.setAttribute('aria-expanded',n.classList.contains('open'))});
document.querySelectorAll('form[data-signup]').forEach(f=>{
  const sp=f.querySelector('[name=source_page]');if(sp)sp.value=location.pathname;
  f.addEventListener('submit',async e=>{
    e.preventDefault();
    const n=f.querySelector('.notice'),b=f.querySelector('button[type=submit],button');
    const key=(f.querySelector('[name=access_key]')||{}).value||'';
    const honey=f.querySelector('[name=botcheck]');
    if(honey&&honey.checked)return;
    if(!key||key==='YOUR_WEB3FORMS_ACCESS_KEY'||f.getAttribute('data-connected')==='false'){
      n.textContent='Signup is not connected yet. The free Agent ID Badge is still available on the thanks page once email is live — or email traciandersonart@gmail.com to enlist.';
      return;
    }
    b.disabled=true;n.textContent='Transmitting on a secure channel…';
    const ac=('AbortController' in window)?new AbortController():null;let timedOut=false;
    const t=setTimeout(()=>{timedOut=true;if(ac)ac.abort()},12000);
    try{
      const r=await fetch(f.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f),signal:ac?ac.signal:undefined});
      clearTimeout(t);
      const j=await r.json().catch(()=>({}));
      if(r.ok&&(j.success===true||j.success==='true')){
        n.textContent='You’re in, agent. Taking you to your free download…';
        const next=(f.querySelector('[name=redirect]')||{}).value||'/thanks.html';
        location.href=next;return;
      }
      throw 0;
    }catch(_){
      clearTimeout(t);
      n.textContent=timedOut
        ?'Channel is slow. Please try again in a minute, or email traciandersonart@gmail.com to enlist.'
        :'Signal jammed. Please try again in a minute, or email traciandersonart@gmail.com to enlist.';
    }
    b.disabled=false;
  });
});
if(/[?&]enlisted=1/.test(location.search))document.querySelectorAll('form[data-signup] .notice').forEach(n=>n.textContent='You’re in, agent. Watch your inbox (and your back).');

/* Unlock Amazon Buy buttons when data-asin is filled (traffic-boost). */
(function () {
  document.querySelectorAll('[data-amazon-slot][data-asin]').forEach(function (el) {
    var asin = (el.getAttribute('data-asin') || '').trim();
    var tag = el.getAttribute('data-tag') || 'traciw02-20';
    if (!asin) return;
    var a = document.createElement('a');
    a.className = 'btn sm';
    a.rel = 'noopener sponsored';
    a.target = '_blank';
    a.href = 'https://www.amazon.com/dp/' + encodeURIComponent(asin) + '?tag=' + encodeURIComponent(tag);
    a.textContent = 'Buy on Amazon';
    a.id = el.id || undefined;
    el.replaceWith(a);
  });
})();

/* Apply the current navigation to pages created by older generators. */
(function(){
 var old=document.querySelector('header.top nav.main#nav');
 if(!old||old.classList.contains('cn-nav'))return;
 old.outerHTML="<nav class=\"main cn-nav\" id=\"nav\" aria-label=\"Main\"><ul class=\"cn-list\"><li><a href=\"/party-kits.html\">Party Kits</a></li><li><a href=\"/conspiraparty-ppt-night.html\">PowerPoint Nights</a></li><li class=\"cn-drop \"><details><summary>Free Stuff</summary><ul><li><a href=\"/free-printables.html\">Free party printables</a></li><li><a href=\"/free-top-secret-party-invitation.html\">Free party invitation</a></li><li><a href=\"/index.html#signup\">Free mini kit</a></li></ul></details></li><li class=\"cn-drop \"><details><summary>The Rabbit Hole</summary><ul><li><a href=\"/memes.html\">Memes</a></li><li><a href=\"/tiktoks.html\">TikToks</a></li><li><a href=\"/shorts.html\">Videos</a></li><li><a href=\"/quiz.html\">Which Conspiracy Are You?</a></li><li><a href=\"/quiz-cryptid.html\">Which Cryptid Are You?</a></li><li><a href=\"/case-files.html\">Case Files</a></li></ul></details></li><li class=\"cn-drop cn-right\"><details><summary>Gift Shop</summary><ul><li><a href=\"/gift-shop.html\">Gift Shop home</a></li><li><a href=\"/conspiracy-gifts.html\">Conspiracy gifts</a></li><li><a href=\"/gift-guide.html\">Gift guide</a></li><li><a href=\"/books.html\">Books</a></li><li><a href=\"/shirts.html\">Shirts</a></li></ul></details></li><li class=\"cn-buy\"><a class=\"cn-buy-link\" href=\"https://www.etsy.com/listing/4652267519\" target=\"_blank\" rel=\"noopener sponsored\">Get the Kit · $12.99</a></li></ul></nav>";
 var logo=document.querySelector('header.top .logo');if(logo)logo.setAttribute('href','/');
 var css=document.createElement('link');css.rel='stylesheet';css.href='/css/shared-nav.css?v=20270101';document.head.appendChild(css);
 var js=document.createElement('script');js.src='/assets/shared-nav.js?v=20270101';document.head.appendChild(js);
})();

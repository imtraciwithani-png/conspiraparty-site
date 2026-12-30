(function(){
  var PAGE='https://conspiraparty.com/tiktoks.html';
  var root=document.getElementById('tt-sections');
  var jump=document.getElementById('tt-jump');
  var tiktokRequested=false;

  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function fmtViews(n){
    if(typeof n!=='number'||!isFinite(n)||n<=0) return '';
    if(n>=1000000) return (n/1000000).toFixed(n>=10000000?0:1).replace(/\.0$/,'')+'M views';
    if(n>=1000) return (n/1000).toFixed(n>=100000?0:1).replace(/\.0$/,'')+'K views';
    return n+' views';
  }
  function shareUrl(hash){return PAGE+'?ref=share'+(hash?'#'+hash:'');}
  function shareButtons(url,text,thumb){
    var t=encodeURIComponent(text), u=encodeURIComponent(url);
    var pin='https://www.pinterest.com/pin/create/button/?url='+u+'&description='+t+(thumb?'&media='+encodeURIComponent(thumb):'');
    return '<div class="tt-share"><span class="lbl">Share:</span>'+
      '<a href="https://x.com/intent/post?text='+t+'&amp;url='+u+'" target="_blank" rel="noopener noreferrer">X</a>'+
      '<a href="https://www.facebook.com/sharer/sharer.php?u='+u+'" target="_blank" rel="noopener noreferrer">Facebook</a>'+
      '<a href="'+pin+'" target="_blank" rel="noopener noreferrer">Pinterest</a>'+
      '<button type="button" data-tt-copy="'+esc(url)+'">Copy link</button></div>';
  }
  function loadTikTok(){
    if(tiktokRequested){
      if(window.tiktokEmbed&&window.tiktokEmbed.lib&&window.tiktokEmbed.lib.render){try{window.tiktokEmbed.lib.render();}catch(e){}}
      return;
    }
    tiktokRequested=true;
    var s=document.createElement('script');
    s.src='https://www.tiktok.com/embed.js';
    s.async=true;
    document.body.appendChild(s);
  }
  function fallback(media){
    var url=media.getAttribute('data-url'), thumb=media.getAttribute('data-thumb'), title=media.getAttribute('data-title');
    media.classList.remove('is-loaded');
    media.innerHTML='<a class="tt-fallback" href="'+esc(url)+'" target="_blank" rel="noopener">'+
      (thumb?'<img src="'+esc(thumb)+'" alt="'+esc(title)+'" loading="lazy">':'')+
      '<span>Watch on TikTok &#9654;</span></a>';
    media.setAttribute('data-state','fallback');
  }
  // If the official blockquote embed has not produced a player, use TikTok's official
  // embed player iframe (tiktok.com/player/v1), which plays the same video on this page.
  function playerFallback(media){
    var id=media.getAttribute('data-id'), title=media.getAttribute('data-title');
    media.classList.add('is-loaded');
    media.classList.add('is-player');
    media.innerHTML='<iframe src="https://www.tiktok.com/player/v1/'+esc(id)+'?music_info=1&amp;description=1" title="'+esc(title)+' (TikTok player)" allow="fullscreen; encrypted-media; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>';
    media.setAttribute('data-state','player');
    var f=media.querySelector('iframe');
    f.addEventListener('error',function(){fallback(media);});
  }
  function activate(media){
    if(media.getAttribute('data-state')) return;
    media.setAttribute('data-state','loading');
    var url=media.getAttribute('data-url'), id=media.getAttribute('data-id'), creator=media.getAttribute('data-creator');
    media.classList.add('is-loaded');
    media.innerHTML='<blockquote class="tiktok-embed" cite="'+esc(url)+'" data-video-id="'+esc(id)+'" style="max-width:605px;min-width:325px">'+
      '<section><a target="_blank" rel="noopener" title="'+esc(creator)+'" href="'+esc(creator)+'">'+esc(creator)+'</a>'+
      '<a target="_blank" rel="noopener" href="'+esc(url)+'">Watch on TikTok</a></section></blockquote>';
    loadTikTok();
    var tries=0;
    var timer=setInterval(function(){
      tries++;
      if(media.querySelector('iframe')){clearInterval(timer);media.setAttribute('data-state','embedded');return;}
      if(tries>=12){clearInterval(timer);playerFallback(media);}
    },500);
  }
  function card(v){
    var hash='v-'+v.id;
    var views=fmtViews(v.views);
    var thumb=v.thumbnail||'';
    var absThumb=thumb?('https://conspiraparty.com/'+thumb):'';
    var art=document.createElement('article');
    art.className='tt-card';
    art.id=hash;
    art.innerHTML=
      '<h3>'+esc(v.title)+'</h3>'+
      '<p class="tt-meta">By <a href="'+esc(v.creatorUrl)+'" target="_blank" rel="noopener">'+esc(v.creator)+'</a>'+
      (views?' <span class="tt-views" title="TikTok plays as of '+esc(v.viewsChecked||'')+'">'+esc(views)+'</span>':'')+
      ' &middot; <a href="'+esc(v.url)+'" target="_blank" rel="noopener">Open on TikTok</a></p>'+
      '<div class="tt-media" data-id="'+esc(v.id)+'" data-url="'+esc(v.url)+'" data-thumb="'+esc(thumb)+'" data-title="'+esc(v.title)+'" data-creator="'+esc(v.creatorUrl)+'">'+
      '<a class="tt-poster" href="'+esc(v.url)+'" target="_blank" rel="noopener" aria-label="Watch '+esc(v.title)+' on TikTok">'+
      (thumb?'<img src="'+esc(thumb)+'" alt="'+esc(v.title)+' (TikTok thumbnail)" loading="lazy" width="480" height="853">':'')+
      '<span class="tt-play">&#9654; Load video</span></a></div>'+
      shareButtons(shareUrl(hash), v.title+' via conspiraparty.com', absThumb);
    return art;
  }
  function render(data){
    var vids=(data.videos||[]).filter(function(v){return v.live!==false;});
    root.innerHTML='';
    if(jump) jump.innerHTML='';
    (data.sections||[]).forEach(function(sec,idx){
      var list=vids.filter(function(v){return v.section===sec.id;});
      if(!list.length) return;
      if(jump){var a=document.createElement('a');a.href='#'+sec.id;a.textContent=sec.title;jump.appendChild(a);}
      var s=document.createElement('section');
      s.className='tt-section'+(idx%2?' alt':'');
      s.id=sec.id;
      s.innerHTML='<div class="wrap"><h2>'+esc(sec.title)+' <span class="n">('+list.length+')</span></h2>'+
        '<p class="tt-blurb">'+esc(sec.blurb||'')+'</p><div class="tt-grid"></div></div>';
      var grid=s.querySelector('.tt-grid');
      list.forEach(function(v){grid.appendChild(card(v));});
      root.appendChild(s);
    });
    var upd=document.getElementById('tt-updated');
    if(upd&&data.updatedLabel) upd.textContent='Last updated: '+data.updatedLabel;
    var mediaEls=root.querySelectorAll('.tt-media');
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(entries){
        entries.forEach(function(en){ if(en.isIntersecting){ io.unobserve(en.target); activate(en.target);} });
      },{rootMargin:'400px 0px'});
      mediaEls.forEach(function(m){io.observe(m);});
    } else {
      mediaEls.forEach(activate);
    }
    if(location.hash){
      var t=document.getElementById(location.hash.slice(1));
      if(t) setTimeout(function(){t.scrollIntoView();},300);
    }
  }
  document.addEventListener('click',function(e){
    var poster=e.target.closest('.tt-poster');
    if(poster){ e.preventDefault(); activate(poster.parentNode); return; }
    var b=e.target.closest('[data-tt-copy]');
    if(b){
      var url=b.getAttribute('data-tt-copy');
      var done=function(){b.classList.add('copied');b.textContent='Copied';setTimeout(function(){b.classList.remove('copied');b.textContent='Copy link';},1600);};
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(url).then(done).catch(function(){window.prompt('Copy link',url);});}
      else window.prompt('Copy link',url);
    }
  });
  fetch('data/tiktoks.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(render).catch(function(){
    root.innerHTML='<div class="wrap"><p class="tt-note">The video list could not load. <a href="https://www.tiktok.com/tag/conspiracy" target="_blank" rel="noopener">Browse conspiracy videos on TikTok</a>.</p></div>';
  });
})();

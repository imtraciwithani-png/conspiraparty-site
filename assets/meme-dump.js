(function(){
  var grid = document.getElementById('dumpGrid');
  if(!grid) return;
  var PAGE = 12;
  var state = { items: [], order: [], shown: PAGE, topic: 'all', type: 'all', q: '', seed: null };
  var topicNames = { q: 'Q and anons', conspiracy: 'Conspiracy', ufos: 'UFOs', cryptids: 'Cryptids', weird: 'Weird' };
  var typeNames = { meme: 'Meme', gif: 'GIF', clip: 'Clip' };

  function mulberry32(a){
    return function(){
      a |= 0; a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function shuffle(arr, seed){
    var rnd = mulberry32(seed);
    var a = arr.slice();
    for(var i=a.length-1;i>0;i--){
      var j = Math.floor(rnd()*(i+1));
      var t=a[i]; a[i]=a[j]; a[j]=t;
    }
    return a;
  }
  function params(){ return new URLSearchParams(location.search); }
  function readUrl(){
    var p = params();
    var seed = parseInt(p.get('seed'), 10);
    state.seed = isFinite(seed) ? seed : Math.floor(Math.random()*1e9);
    state.topic = p.get('topic') || 'all';
    state.type = p.get('type') || 'all';
    state.q = p.get('q') || '';
  }
  function arrangementUrl(){
    var p = new URLSearchParams();
    p.set('ref','share');
    p.set('seed', String(state.seed));
    if(state.topic !== 'all') p.set('topic', state.topic);
    if(state.type !== 'all') p.set('type', state.type);
    if(state.q) p.set('q', state.q);
    return 'https://conspiraparty.com/memes.html?' + p.toString() + '#meme-dump';
  }
  function memeUrl(it){
    return 'https://conspiraparty.com/memes.html?ref=share#' + it.id;
  }
  function hay(it){
    return [it.caption, it.text, it.handle, (it.topics||[]).join(' '), it.type].join(' ').toLowerCase();
  }
  function filtered(){
    var q = state.q.trim().toLowerCase();
    return state.order.filter(function(it){
      if(state.topic !== 'all' && (it.topics||[]).indexOf(state.topic) === -1) return false;
      if(state.type !== 'all' && it.type !== state.type) return false;
      if(q && hay(it).indexOf(q) === -1) return false;
      return true;
    });
  }
  function esc(s){
    return String(s||'').replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; });
  }
  function mediaHtml(it, big){
    if(it.type === 'gif' || it.type === 'clip'){
      return '<video referrerpolicy="no-referrer" src="'+esc(it.src)+'" poster="'+esc(it.poster||'')+'" muted loop playsinline preload="metadata" '+(big?'controls autoplay':'')+' aria-label="'+esc(it.caption)+'"></video>';
    }
    var src = it.src + (it.src.indexOf('?')===-1 ? '?name=small' : '');
    if(big) src = it.src + (it.src.indexOf('?')===-1 ? '?name=large' : '');
    return '<img src="'+esc(src)+'" alt="'+esc(it.caption || ('Meme from @'+it.handle))+'" loading="lazy" referrerpolicy="no-referrer" decoding="async">';
  }
  function shareButtons(url, text, image){
    var eu = encodeURIComponent(url);
    var et = encodeURIComponent(text);
    var ei = encodeURIComponent(image || '');
    return '<div class="share-box meme-share" data-share-url="'+esc(url)+'" data-share-text="'+esc(text)+'" data-share-image="'+esc(image||'')+'">'
      + '<button class="btn sm share-native" data-share type="button">Share this</button>'
      + '<div class="share-links" hidden>'
      + '<a class="btn sm" href="https://x.com/intent/post?text='+et+'&amp;url='+eu+'" rel="noopener noreferrer" target="_blank">X</a>'
      + '<a class="btn sm" href="https://www.facebook.com/sharer/sharer.php?u='+eu+'" rel="noopener noreferrer" target="_blank">Facebook</a>'
      + '<a class="btn sm" href="https://www.pinterest.com/pin/create/button/?url='+eu+'&amp;description='+et+'&amp;media='+ei+'" rel="noopener noreferrer" target="_blank">Pinterest</a>'
      + '<button class="btn sm share-copy" data-copy type="button">Copy link</button>'
      + '</div></div>';
  }
  function card(it){
    var label = typeNames[it.type] || 'Meme';
    return '<article class="dump-card" id="'+esc(it.id)+'" data-id="'+esc(it.id)+'" tabindex="0" role="button" aria-label="Open meme: '+esc(it.caption)+'">'
      + '<span class="dump-type">'+esc(label)+'</span>'
      + '<div class="dump-media">'+mediaHtml(it,false)+'</div>'
      + '<p class="dump-cap">'+esc(it.caption)+'</p>'
      + '<p class="dump-by"><a href="'+esc(it.post)+'" target="_blank" rel="noopener" data-stop>@'+esc(it.handle)+' on X</a></p>'
      + '</article>';
  }
  function render(){
    var list = filtered();
    var slice = list.slice(0, state.shown);
    grid.innerHTML = slice.map(card).join('');
    var count = document.getElementById('dumpCount');
    if(count) count.textContent = slice.length + ' of ' + list.length + ' showing · ' + state.items.length + ' in the dump';
    var more = document.getElementById('dumpMore');
    if(more) more.hidden = slice.length >= list.length;
    var empty = document.getElementById('dumpEmpty');
    if(empty) empty.hidden = list.length !== 0;
    var seedLabel = document.getElementById('dumpSeed');
    if(seedLabel) seedLabel.textContent = String(state.seed);
    document.querySelectorAll('[data-topic]').forEach(function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-topic')===state.topic ? 'true':'false'); });
    document.querySelectorAll('[data-type]').forEach(function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-type')===state.type ? 'true':'false'); });
    var search = document.getElementById('dumpSearch');
    if(search && search.value !== state.q) search.value = state.q;
    var shareArr = document.getElementById('dumpShareArrangement');
    if(shareArr){
      var url = arrangementUrl();
      shareArr.setAttribute('data-share-url', url);
      var box = shareArr;
      box.querySelectorAll('a[href*="x.com/intent"]').forEach(function(a){ a.href = 'https://x.com/intent/post?text='+encodeURIComponent('My arrangement of the Conspiraparty Meme Dump')+'&url='+encodeURIComponent(url); });
      box.querySelectorAll('a[href*="facebook.com/sharer"]').forEach(function(a){ a.href = 'https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url); });
      box.querySelectorAll('a[href*="pinterest.com"]').forEach(function(a){ a.href = 'https://www.pinterest.com/pin/create/button/?url='+encodeURIComponent(url)+'&description='+encodeURIComponent('My arrangement of the Conspiraparty Meme Dump'); });
    }
    grid.querySelectorAll('video').forEach(function(v){ v.play().catch(function(){}); });
  }
  function openLightbox(id){
    var it = state.items.find(function(x){ return x.id === id; });
    if(!it) return;
    var lb = document.getElementById('dumpLightbox');
    var url = memeUrl(it);
    var img = it.type === 'meme' ? it.src : (it.poster || it.src);
    lb.querySelector('.lb-media').innerHTML = mediaHtml(it, true);
    lb.querySelector('.lb-cap').textContent = it.caption || '';
    lb.querySelector('.lb-by').innerHTML = '<a href="'+esc(it.post)+'" target="_blank" rel="noopener">@'+esc(it.handle)+' · View original on X</a>';
    lb.querySelector('.lb-share').innerHTML = shareButtons(url, (it.caption ? it.caption + ' — ' : '') + 'from @' + it.handle + ' on the Conspiraparty Meme Dump', img);
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
    if(history.replaceState) history.replaceState(null, '', '#'+it.id);
    lb.querySelector('.lb-close').focus();
  }
  function closeLightbox(){
    var lb = document.getElementById('dumpLightbox');
    lb.hidden = true;
    lb.querySelector('.lb-media').innerHTML = '';
    document.body.style.overflow = '';
  }

  readUrl();
  fetch('data/memes.json').then(function(r){ return r.json(); }).then(function(data){
    state.items = data.items || [];
    state.order = shuffle(state.items, state.seed);
    render();
    var hash = decodeURIComponent((location.hash||'').slice(1));
    if(hash && state.items.some(function(it){ return it.id === hash; })){
      var cardEl = document.getElementById(hash);
      if(!cardEl){
        var list = filtered();
        var idx = list.findIndex(function(it){ return it.id === hash; });
        if(idx >= 0){ state.shown = Math.max(state.shown, idx+1); render(); }
      }
      openLightbox(hash);
    }
  }).catch(function(){
    var empty = document.getElementById('dumpEmpty');
    if(empty){ empty.hidden = false; empty.textContent = 'The dump did not load. Refresh, or browse the memes below.'; }
  });

  document.getElementById('dumpShuffle').addEventListener('click', function(){
    state.seed = Math.floor(Math.random()*1e9);
    state.order = shuffle(state.items, state.seed);
    state.shown = PAGE;
    render();
  });
  document.getElementById('dumpMore').addEventListener('click', function(){
    state.shown += PAGE;
    render();
  });
  document.getElementById('dumpSearch').addEventListener('input', function(e){
    state.q = e.target.value;
    state.shown = PAGE;
    render();
  });
  document.querySelectorAll('[data-topic]').forEach(function(b){
    b.addEventListener('click', function(){
      state.topic = b.getAttribute('data-topic');
      state.shown = PAGE;
      render();
    });
  });
  document.querySelectorAll('[data-type]').forEach(function(b){
    b.addEventListener('click', function(){
      state.type = b.getAttribute('data-type');
      state.shown = PAGE;
      render();
    });
  });
  grid.addEventListener('click', function(e){
    if(e.target.closest('[data-stop]')) return;
    var cardEl = e.target.closest('.dump-card');
    if(cardEl) openLightbox(cardEl.getAttribute('data-id'));
  });
  grid.addEventListener('keydown', function(e){
    if(e.key !== 'Enter' && e.key !== ' ') return;
    var cardEl = e.target.closest('.dump-card');
    if(cardEl){ e.preventDefault(); openLightbox(cardEl.getAttribute('data-id')); }
  });
  document.getElementById('dumpLightbox').addEventListener('click', function(e){
    if(e.target.id === 'dumpLightbox' || e.target.closest('.lb-close')) closeLightbox();
  });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape') closeLightbox();
  });
  var copyArr = document.getElementById('dumpCopyArrangement');
  if(copyArr){
    copyArr.addEventListener('click', function(){
      var url = arrangementUrl();
      var done = function(){ copyArr.textContent = 'Copied'; setTimeout(function(){ copyArr.textContent = 'Share this arrangement'; }, 1600); };
      if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done).catch(function(){ window.prompt('Copy link', url); });
      else window.prompt('Copy link', url);
    });
  }
})();

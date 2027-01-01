(function () {
  'use strict';
  if (window.cpBuyTracking) return;
  window.cpBuyTracking = true;
  var products = {
    '4652267519':'partykit','e35cf6ce46':'partykit',
    '4652264278':'who-leaked-the-files','48c4007b56':'who-leaked-the-files',
    '4652268191':'powerpoint-night','0c00270052':'powerpoint-night',
    '4652309303':'the-truth-is-out-there','af602f09e4':'the-truth-is-out-there',
    '4652279236':'junior-cryptid-scout',
    '4652283498':'thanksgiving-cards',
    '4652304498':'santa-is-watching','c5f9f86f69':'santa-is-watching',
    '4652283904':'christmas-bingo',
    '4652269989':'office-party',
    '4652263584':'powerpoint-invite',
    '4652284324':'christmas-cards',
    '40c34c047d':'nye-kit',
    'b4f63cbaaa':'whos-q',
    '70f5e60abb':'all-kits-bundle',
    '0a6bc6a07b':'holiday-bundle',
    '462a740370':'deck-6pack','9e01724bfc':'deck-3pack',
    'B0HQ45988X':'suspicious-road-trip-guide',
    'B0HNN4MKFY':'ufo-sighting-journal',
    'B0HNSJM3FG':'things-that-dont-add-up',
    'B0HQYNL1TF':'odd-occurrences-journal',
    '0929385225':'behold-a-pale-horse','4vc89n1':'behold-a-pale-horse',
    '0952614766':'the-biggest-secret','4fuBIf9':'the-biggest-secret'
  };
  function clean(v) {
    return String(v || '').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'') || 'store';
  }
  function classify(href) {
    var u;
    try { u = new URL(href,location.href); } catch(e) { return null; }
    if (!/^https?:$/.test(u.protocol)) return null;
    var h=u.hostname.toLowerCase().replace(/^www\./,'');
    var store='',m=null;
    if(h==='etsy.com'||h.endsWith('.etsy.com')||h==='etsy.me'){
      if(/\/(sign_in|signin)$/.test(u.pathname))return null;
      store='etsy';m=u.pathname.match(/\/listing\/(\d+)/);
    }else if(h==='ko-fi.com'||h.endsWith('.ko-fi.com')){
      store='kofi';m=u.pathname.match(/\/s\/([^/]+)/);
    }else if(h==='amzn.to'||h==='a.co'){
      store='amazon';m=u.pathname.match(/^\/([^/]+)/);
    }else if(/(^|\.)amazon\.[a-z.]+$/.test(h)){
      store='amazon';m=u.pathname.match(/\/(?:dp|gp\/product|clp)\/([A-Z0-9]{10})/i);
    }else if(h==='gumroad.com'||h.endsWith('.gumroad.com')){
      store='gumroad';m=u.pathname.match(/\/l\/([^/]+)/);
    }else if(/(^|\.)(zazzle|redbubble|spreadshirt|payhip)\.com$/.test(h)){
      store=h.match(/(zazzle|redbubble|spreadshirt|payhip)/)[1];
    }
    if(!store)return null;
    var id=m?m[1]:'store';
    return {store:store,product:products[id]||clean(id)};
  }
  var queue=[];
  function send(ev) {
    try {
      if(window.goatcounter && typeof window.goatcounter.count==='function'){
        window.goatcounter.count(ev);
        return true;
      }
    }catch(e){return true;}
    return false;
  }
  function flush(){
    if(!(window.goatcounter && typeof window.goatcounter.count==='function'))return;
    queue.splice(0).forEach(send);
  }
  var gc=document.querySelector('script[data-goatcounter]');
  if(gc)gc.addEventListener('load',flush);
  function record(ev){
    if(send(ev))return;
    // Persist the event before leaving the page if the analytics script is still loading.
    try {
      var local=/^(localhost|127\.|10\.|192\.168\.)/.test(location.hostname)||location.protocol==='file:';
      var skip=false;
      try{skip=localStorage.getItem('skipgc')==='t';}catch(e){}
      if(local||skip||location!==parent.location){
        if(queue.length<30)queue.push(ev);
        return;
      }
      if(gc && navigator.sendBeacon){
        var url=gc.getAttribute('data-goatcounter')+'?p='+encodeURIComponent(ev.path)+'&t='+encodeURIComponent(ev.title)+'&e=true&rnd='+Math.random().toString(36).slice(2);
        if(navigator.sendBeacon(url))return;
      }
    }catch(e){}
    if(queue.length<30)queue.push(ev);
  }
  function onClick(e){
    if(e.type==='auxclick' && e.button!==1)return;
    if(e.type==='click' && e.button!==0)return;
    var t=e.target;
    if(t&&t.nodeType!==1)t=t.parentElement;
    var a=t&&t.closest?t.closest('a[href]'):null;
    if(!a)return;
    var c=classify(a.getAttribute('href'));
    if(!c)return;
    record({path:'click-buy-'+c.store+'-'+c.product,title:'Buy click: '+c.store+' / '+c.product+' / '+location.pathname,event:true});
  }
  document.addEventListener('click',onClick,true);
  document.addEventListener('auxclick',onClick,true);

  function init(){
    var boxes=document.querySelectorAll('[data-cv-trigger]');
    boxes.forEach(function(box){
      var triggers=(box.getAttribute('data-cv-trigger')||'').split(',').map(function(s){return s.trim();}).filter(Boolean);
      function reveal(e){
        var t=e.target;
        if(t&&t.nodeType!==1)t=t.parentElement;
        if(!t||!t.closest)return;
        for(var i=0;i<triggers.length;i++){
          if(t.closest(triggers[i])){
            box.hidden=false;
            return;
          }
        }
      }
      document.addEventListener('click',reveal);
      document.addEventListener('submit',reveal);
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
  else init();
})();

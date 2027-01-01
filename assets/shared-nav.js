(function () {
  'use strict';
  function init() {
    var header=document.querySelector('header.top');
    var nav=header&&header.querySelector('nav.cn-nav');
    var button=header&&header.querySelector('.menu-btn');
    if(!nav||!button)return;
    function close(focus) {
      nav.classList.remove('open');
      button.setAttribute('aria-expanded','false');
      button.textContent='Menu';
      nav.querySelectorAll('details[open]').forEach(function(d){d.open=false;});
      if(focus)button.focus();
    }
    // Own the toggle so pages load only one menu behavior.
    button.type='button';
    window.addEventListener('click',function(e) {
      var target=e.target;
      if(!target||!target.closest)return;
      if(target.closest('.menu-btn')===button) {
        e.preventDefault();
        e.stopImmediatePropagation();
        var open=!nav.classList.contains('open');
        nav.classList.toggle('open',open);
        button.setAttribute('aria-expanded',String(open));
        button.textContent=open?'Close':'Menu';
        if(!open)nav.querySelectorAll('details[open]').forEach(function(d){d.open=false;});
        return;
      }
      if(!header.contains(target)) {
        close(false);
        return;
      }
      var link=target.closest('nav.cn-nav a');
      if(link)close(false);
    },true);
    document.addEventListener('keydown',function(e) {
      if(e.key!=='Escape')return;
      var opened=nav.querySelector('details[open]');
      if(nav.classList.contains('open'))close(true);
      else if(opened) {
        opened.open=false;
        opened.querySelector('summary').focus();
      }
    });
    nav.querySelectorAll('details').forEach(function(d) {
      d.addEventListener('toggle',function() {
        if(d.open)nav.querySelectorAll('details[open]').forEach(function(other){if(other!==d)other.open=false;});
      });
    });
    document.addEventListener('focusin',function(e) {
      if(!header.contains(e.target))close(false);
    });
    var mq=window.matchMedia('(min-width:1181px)');
    if(mq.addEventListener)mq.addEventListener('change',function(){close(false);});

    // Track the shared purchase button on pages without the main buy tracker.
    document.addEventListener('click',function(e) {
      var target=e.target;
      if(e.type==='auxclick'&&e.button!==1)return;
      var link=target&&target.closest?target.closest('.cn-buy-link'):null;
      if(!link||window.cpBuyTracking)return;
      var ev={path:'click-buy-etsy-partykit',title:'Buy click: etsy / partykit / '+location.pathname,event:true};
      try {
        if(window.goatcounter&&typeof window.goatcounter.count==='function')window.goatcounter.count(ev);
        else {
          var gc=document.querySelector('script[data-goatcounter]');
          var local=/^(localhost|127\.|10\.|192\.168\.)/.test(location.hostname)||location.protocol==='file:';
          var skip=false;
          try{skip=localStorage.getItem('skipgc')==='t';}catch(_){}
          if(gc&&!local&&!skip&&navigator.sendBeacon) {
            navigator.sendBeacon(gc.getAttribute('data-goatcounter')+'?p='+encodeURIComponent(ev.path)+'&t='+encodeURIComponent(ev.title)+'&e=true&rnd='+Math.random().toString(36).slice(2));
          }
        }
      }catch(_){}
    },true);
    document.addEventListener('auxclick',function(e) {
      var link=e.target&&e.target.closest?e.target.closest('.cn-buy-link'):null;
      if(e.button!==1||!link||window.cpBuyTracking)return;
      try {
        if(window.goatcounter&&typeof window.goatcounter.count==='function')
          window.goatcounter.count({path:'click-buy-etsy-partykit',title:'Buy click: etsy / partykit / '+location.pathname,event:true});
      }catch(_){}
    },true);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
  else init();
})();

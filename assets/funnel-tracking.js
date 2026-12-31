(function () {
  'use strict';
  var queue = [];
  var products = {
    '462a740370':'deck-6pack',
    '9e01724bfc':'deck-3pack',
    'd38774aa9a':'deck-sky',
    '9f66658fb3':'deck-declassified',
    '3dbb8484ab':'deck-dead-internet',
    'ee06b3b250':'deck-groceries',
    '5c585f31bd':'deck-antarctica',
    '1d46d2f55d':'deck-celebrity-clones',
    '40c34c047d':'nye-kit',
    '4502272966':'flagship-kit',
    '4652267519':'flagship-kit',
    'e35cf6ce46':'flagship-kit',
    '0c00270052':'powerpoint-party-kit'
  };
  function clean(v) {
    return String(v || '').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'') || 'home';
  }
  var page = clean(location.pathname.replace(/\.html$/, '').replace(/^\/?index$/, ''));
  function send(path, title) {
    try {
      if (window.goatcounter && typeof window.goatcounter.count === 'function') {
        window.goatcounter.count({path:path, title:title, event:true});
        return true;
      }
    } catch (e) { return true; }
    return false;
  }
  function track(path, title) {
    if (!send(path,title) && queue.length < 30) queue.push([path,title]);
  }
  function flush() {
    if (!(window.goatcounter && typeof window.goatcounter.count === 'function')) return;
    var pending = queue.splice(0);
    pending.forEach(function (e) { send(e[0],e[1]); });
  }
  var gc = document.querySelector('script[data-goatcounter]');
  if (gc) {
    gc.addEventListener('load',flush);
    gc.addEventListener('error',function () { queue.length = 0; });
  }
  window.cpFunnelTrack = track;

  function onClick(e) {
    try {
      if (e.type === 'auxclick' && e.button !== 1) return;
      var target = e.target;
      if (target && target.nodeType !== 1) target = target.parentElement;
      var a = target && target.closest ? target.closest('a[href]') : null;
      if (!a) return;
      var u = new URL(a.href,location.href);
      var host = u.hostname.toLowerCase();
      var placement = 'content';
      if (a.closest('.sticky-cta,.cp-sticky-funnel')) placement = 'sticky';
      else if (a.closest('.cp-funnel-card')) placement = 'callout';
      else if (a.closest('.v2-hero,.qfn-hero-grid')) placement = 'hero';
      else if (a.closest('header,nav')) placement = 'nav';
      else if (a.closest('footer')) placement = 'footer';
      else {
        var sec = a.closest('section[id]');
        if (sec) placement = clean(sec.id);
      }
      var store = '';
      if (host === 'ko-fi.com' || host.endsWith('.ko-fi.com')) store = 'kofi';
      else if (host === 'etsy.com' || host.endsWith('.etsy.com')) store = 'etsy';
      if (store) {
        var m = store === 'etsy' ? u.pathname.match(/\/listing\/(\d+)/) : u.pathname.match(/\/s\/([^/]+)/);
        var id = m ? m[1] : 'store';
        var product = products[id] || clean(id);
        track('outbound-click-' + store + '-' + product + '-' + page + '-' + placement,
              'Outbound click to ' + (store === 'etsy' ? 'Etsy' : 'Ko-fi') + ': ' + product);
        return;
      }
      if (u.origin === location.origin) {
        var dl = u.pathname.match(/\.(pptx|pdf)$/i);
        if (dl) {
          var file = clean(u.pathname.split('/').pop().replace(/\.(pptx|pdf)$/i,''));
          track('download-' + file + '-' + dl[1].toLowerCase() + '-' + page,
                'Free download click: ' + file + ' .' + dl[1].toLowerCase());
        } else if (/\/q-fake-news\.html$/.test(u.pathname) && page !== 'q-fake-news') {
          track('funnel-' + page + '-to-free-deck','Funnel navigation to free PowerPoint Night deck');
        }
      }
    } catch (err) {}
  }
  document.addEventListener('click',onClick,true);
  document.addEventListener('auxclick',onClick,true);
})();

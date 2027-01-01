(function(){
  var form = document.getElementById('ah-starter-form');
  var box = document.getElementById('ah-starter-downloads');
  var notice = document.getElementById('ah-starter-notice');
  var KEY = 'asp-unlocked';
  function reveal(msg){
    box.hidden = false;
    notice.textContent = msg || '';
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
  }
  try { if (localStorage.getItem(KEY) === '1') reveal(''); } catch (e) {}
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var honey = form.querySelector('[name=botcheck]');
    if (honey && honey.checked) return;
    var email = form.querySelector('[name=email]');
    if (!email.checkValidity()) { email.reportValidity(); return; }
    var btn = form.querySelector('button[type=submit]');
    if (btn.disabled) return;
    btn.disabled = true;
    notice.textContent = 'Opening the file…';
    var done = false;
    function finish(ok){
      if (done) return;
      done = true;
      clearTimeout(timer);
      if (ok) {
        reveal('You’re in. Your download is below.');
        if (window.fbq) { try { fbq('track', 'Lead', {content_name: 'Free Printable Signup — Anon Starter Pack'}); } catch (err) {} }
        try { if (window.cpFunnelTrack) window.cpFunnelTrack('optin-success-anon-starter-pack', 'Confirmed free printable opt-in: Anon Starter Pack'); } catch (err) {}
      } else {
        reveal('Your download is below, but we couldn’t save your email. You can try submitting the form again.');
        try { if (window.cpFunnelTrack) window.cpFunnelTrack('optin-fail-anon-starter-pack', 'Failed free printable opt-in: Anon Starter Pack'); } catch (err) {}
      }
      btn.disabled = false;
    }
    var ac = ('AbortController' in window) ? new AbortController() : null;
    var timer = setTimeout(function(){ finish(false); if (ac) ac.abort(); }, 8000);
    fetch(form.action, {method:'POST', headers:{'Accept':'application/json'}, body:new FormData(form), signal: ac ? ac.signal : undefined})
      .then(function(r){
        if (!r.ok) throw new Error('Submission failed');
        return r.json();
      })
      .then(function(j){ finish(!!j && (j.success === true || j.success === 'true')); })
      .catch(function(){ finish(false); });
  });
})();

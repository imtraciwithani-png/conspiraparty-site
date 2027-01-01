(function(){
  document.querySelectorAll('form[data-q-top-signup]').forEach(function(form){
    var card=form.closest('.qts');
    var downloads=card.querySelector('.qts-downloads');
    var notice=form.querySelector('.qts-notice');
    var source=form.querySelector('[name="source_tag"]').value;
    function track(path,title){try{if(window.cpFunnelTrack)window.cpFunnelTrack(path,title);}catch(e){}}
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var honey=form.querySelector('[name="botcheck"]');
      if(honey&&honey.checked)return;
      var email=form.querySelector('[name="email"]');
      if(!email.checkValidity()){email.reportValidity();return;}
      var btn=form.querySelector('button[type="submit"]');
      if(btn.disabled)return;
      btn.disabled=true;
      notice.textContent='Opening the file…';
      var done=false;
      function finish(ok){
        if(done)return;
        done=true;
        clearTimeout(timer);
        downloads.hidden=false;
        if(ok){
          notice.textContent='You’re in. Your downloads are below.';
          try{localStorage.setItem('asp-unlocked','1');}catch(err){}
          if(window.fbq){try{fbq('track','Lead',{content_name:'Free Printable Signup — Anon Starter Pack'});}catch(err){}}
          track('optin-success-anon-starter-pack','Confirmed free printable opt-in: Anon Starter Pack');
          track('optin-success-'+source,'Confirmed opt-in: '+source);
        }else{
          notice.textContent='Your downloads are below, but we couldn’t save your email. You can try submitting the form again.';
          track('optin-fail-anon-starter-pack','Failed free printable opt-in: Anon Starter Pack');
        }
        btn.disabled=false;
      }
      var ac=('AbortController' in window)?new AbortController():null;
      var timer=setTimeout(function(){finish(false);if(ac)ac.abort();},8000);
      fetch(form.action,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(form),signal:ac?ac.signal:undefined})
        .then(function(r){if(!r.ok)throw new Error('Submission failed');return r.json();})
        .then(function(j){finish(!!j&&(j.success===true||j.success==='true'));})
        .catch(function(){finish(false);});
    });
  });
})();

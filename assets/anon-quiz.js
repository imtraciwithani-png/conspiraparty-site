
(function(){
 'use strict';
 var D={"results": [{"key": "baker", "name": "The Baker", "url": "/which-anon-are-you/the-baker.html"}, {"key": "lurker", "name": "The Lurker", "url": "/which-anon-are-you/the-lurker.html"}, {"key": "meme", "name": "The Meme Warrior", "url": "/which-anon-are-you/the-meme-warrior.html"}, {"key": "digger", "name": "The Digger", "url": "/which-anon-are-you/the-digger.html"}, {"key": "decoder", "name": "The Night-Shift Decoder", "url": "/which-anon-are-you/the-night-shift-decoder.html"}, {"key": "newcomer", "name": "The Curious Newcomer", "url": "/which-anon-are-you/the-curious-newcomer.html"}, {"key": "grandma", "name": "The Patriot Grandma", "url": "/which-anon-are-you/the-patriot-grandma.html"}, {"key": "host", "name": "The Briefing Host", "url": "/which-anon-are-you/the-briefing-host.html"}], "questions": [{"q": "It's 3:17 AM and a new post just landed. Your first move?", "a": [{"k": "baker", "t": "Start the dough. This deserves a full write-up, and possibly actual bread."}, {"k": "lurker", "t": "Settle in with my tea and read every single reply."}, {"k": "meme", "t": "Get a perfectly timed meme out before my coffee finishes brewing."}, {"k": "digger", "t": "Open seventeen tabs and compare it with everything posted before."}]}, {"q": "A friend asks you, \"Okay, what does WWG1WGA mean?\"", "a": [{"k": "decoder", "t": "First, let's talk about the letter counts. I have a notebook for this."}, {"k": "newcomer", "t": "I just learned this one! Let me show you my highlighted notes."}, {"k": "grandma", "t": "Forward them a helpful explainer, two follow-ups, and a sunflower."}, {"k": "host", "t": "Invite everyone over Thursday. I'll bring slides and snacks."}]}, {"q": "Pick the accessory you'd wear to the anon meetup.", "a": [{"k": "baker", "t": "An apron with flour on it that says DOUGH YOUR OWN RESEARCH."}, {"k": "lurker", "t": "A very comfortable hoodie. Best seat in the back corner."}, {"k": "decoder", "t": "A wristwatch that I'm convinced is trying to tell me something."}, {"k": "newcomer", "t": "A name tag that says HELLO, I HAVE QUESTIONS!"}]}, {"q": "The Wi-Fi goes out right in the middle of a great thread.", "a": [{"k": "meme", "t": "Write three captions now so the memes are ready when it's back."}, {"k": "digger", "t": "Light a lamp and sort through my printed notes and binders."}, {"k": "grandma", "t": "Call every relative. No Wi-Fi has ever stopped my distribution."}, {"k": "host", "t": "Unplugged briefing! Everybody grab a flashlight and a whiteboard marker."}]}, {"q": "Which compliment would make your whole week?", "a": [{"k": "baker", "t": "\"Your latest bake made the whole week make sense.\""}, {"k": "meme", "t": "\"I laughed so hard I saved this meme in four different folders.\""}, {"k": "decoder", "t": "\"How did you notice that number before anyone else?\""}, {"k": "grandma", "t": "\"I check your forwards before I check the morning news.\""}]}, {"q": "Your phone's camera roll is mostly...", "a": [{"k": "lurker", "t": "Quietly saved screenshots of the very best posts."}, {"k": "digger", "t": "Close-ups of footnotes, circled and underlined."}, {"k": "newcomer", "t": "New acronyms I want to look up later."}, {"k": "host", "t": "Slide drafts and extremely well-organized snack tables."}]}, {"q": "You've got a free Saturday afternoon. What sounds perfect?", "a": [{"k": "baker", "t": "Combining this week's clues into one tidy post for everybody."}, {"k": "digger", "t": "Following one link until it becomes a beautifully organized binder."}, {"k": "newcomer", "t": "Asking experienced anons where a curious person should start."}, {"k": "grandma", "t": "Putting together a cheerful roundup for the entire family."}]}, {"q": "You're spending the weekend at a cozy cabin. What's in your bag?", "a": [{"k": "lurker", "t": "A blanket and every saved thread I plan to reread."}, {"k": "meme", "t": "A folder of templates named FINAL, FINAL2, and ACTUALLY FINAL."}, {"k": "decoder", "t": "Coffee, a flashlight, and my notebook full of number patterns."}, {"k": "host", "t": "A portable projector. The cabin has guests, doesn't it?"}]}]};
 var params=new URLSearchParams(location.search);
 function track(path,title){try{if(window.cpFunnelTrack)window.cpFunnelTrack(path,title);}catch(e){}}
 document.querySelectorAll('[data-aq-share]').forEach(function(a){
   a.addEventListener('click',function(){track('anon-quiz-share-'+a.getAttribute('data-aq-share'),'Which Anon Are You? share');});
 });
 document.querySelectorAll('[data-aq-copy]').forEach(function(b){
  b.addEventListener('click',function(){
   var url=b.getAttribute('data-aq-copy'), status=b.closest('.aq-shares').nextElementSibling;
   function success(){b.textContent='Copied!';status.textContent='Link copied. Send it to your favorite anon.';setTimeout(function(){b.textContent='Copy link';},2200);}
   function fallback(){
     var t=document.createElement('textarea');t.value=url;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();
     var ok=false;try{ok=document.execCommand('copy');}catch(e){}t.remove();b.focus();
     if(ok)success();else{
       status.textContent='Copy this link: ';
       var input=document.createElement('input');input.className='aq-fallback';input.value=url;input.readOnly=true;input.setAttribute('aria-label','Link to copy');status.appendChild(input);input.select();
     }
   }
   track('anon-quiz-share-copy','Which Anon Are You? copy link');
   if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(success).catch(fallback);else fallback();
  });
 });

 var result=document.querySelector('[data-result]');
 if(result){
  var key=result.getAttribute('data-result');
  var saved=null;try{saved=JSON.parse(sessionStorage.getItem('aq-result')||'null');}catch(e){}
  if(params.get('ref')==='share'){document.getElementById('aq-visitor').hidden=false;}
  else if(saved&&saved.key===key){
   document.getElementById('aq-result-label').textContent='Your anon type';
   var runner=D.results.filter(function(r){return r.key===saved.runner;})[0];
   if(runner){
    var p=document.getElementById('aq-runner');p.textContent='Your runner-up badge: ';
    var a=document.createElement('a');a.href=runner.url;a.textContent=runner.name;p.appendChild(a);p.hidden=false;
   }
  }
 }
 var start=document.getElementById('aq-start');
 if(start){
  var match=D.results.filter(function(r){return r.key===params.get('r');})[0];
  if(match){location.replace(match.url+location.search);return;}
  var answers=[], index=0, locked=false;
  var section=document.getElementById('quiz');
  function motion(){return window.matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth';}
  function render(){
   var q=D.questions[index];
   document.getElementById('aq-count').textContent='Question '+(index+1)+' of '+D.questions.length;
   var pr=document.getElementById('aq-progress');pr.value=index+1;
   var heading=document.getElementById('aq-question');heading.textContent=q.q;
   var opts=document.getElementById('aq-options');opts.textContent='';
   q.a.forEach(function(a,i){
    var b=document.createElement('button');b.type='button';b.className='aq-option';b.setAttribute('data-key',a.k);
    var l=document.createElement('span');l.className='aq-letter';l.textContent='ABCD'[i];l.setAttribute('aria-hidden','true');
    var t=document.createElement('span');t.textContent=a.t;b.appendChild(l);b.appendChild(t);
    b.addEventListener('click',function(){
      if(locked)return;
      answers[index]=a.k;answers=answers.slice(0,index+1);
      if(index<D.questions.length-1){index++;render();}else finish();
    });
    opts.appendChild(b);
   });
   document.getElementById('aq-back').hidden=index===0;
   heading.focus({preventScroll:true});
   section.scrollIntoView({behavior:motion(),block:'start'});
  }
  function begin(e){
   if(e)e.preventDefault();
   answers=[];index=0;locked=false;section.hidden=false;
   track('anon-quiz-start','Which Anon Are You? started');
   render();
  }
  function finish(){
   locked=true;
   var counts={};D.results.forEach(function(r){counts[r.key]=0;});
   answers.forEach(function(k){counts[k]++;});
   var order=D.results.slice().sort(function(a,b){
     return counts[b.key]-counts[a.key] || answers.lastIndexOf(b.key)-answers.lastIndexOf(a.key);
   });
   var win=order[0];
   try{sessionStorage.setItem('aq-result',JSON.stringify({key:win.key,runner:counts[order[1].key]>0?order[1].key:null}));}catch(e){}
   try{sessionStorage.setItem('aq-completed',win.key);}catch(e){}
   location.assign(win.url);
  }
  start.addEventListener('click',begin);
  document.getElementById('aq-back').addEventListener('click',function(){if(index>0){index--;render();}});
  window.addEventListener('pageshow',function(){locked=false;});
  if(params.get('start')==='1')begin();
 }
 if(result){
  try{
   var completed=sessionStorage.getItem('aq-completed');
   if(completed===result.getAttribute('data-result')){
    sessionStorage.removeItem('aq-completed');
    window.addEventListener('DOMContentLoaded',function(){track('anon-quiz-complete-'+completed,'Which Anon Are You? completed: '+completed);});
   }
  }catch(e){}
 }
 var form=document.getElementById('qfn-form');
 if(form){
  var box=document.getElementById('qfn-downloads'),notice=document.getElementById('qfn-notice');
  var KEY='which-anon-quiz-unlocked',SUBJECT='Quiz Signup — Which Anon Are You?';
  function reveal(msg){
   box.hidden=false;notice.textContent=msg||'';
   try{
    ['which-anon-quiz-unlocked','qff-unlocked'].forEach(function(k){localStorage.setItem(k,'1');});
   }catch(e){}
  }
  try{if(localStorage.getItem(KEY)==='1')box.hidden=false;}catch(e){}
  form.addEventListener('submit',function(ev){
   ev.preventDefault();
   var honey=form.querySelector('[name=botcheck]');if(honey&&honey.checked)return;
   var email=form.querySelector('[name=email]');if(!email.checkValidity()){email.reportValidity();return;}
   var btn=form.querySelector('button[type=submit]');if(btn.disabled)return;
   btn.disabled=true;notice.textContent='Opening your freebies…';
   var done=false;
   function finish(ok){
    if(done)return;done=true;clearTimeout(timer);
    if(ok){
     reveal('You’re in. Your downloads are below.');
     form.classList.add('aq-done');
     if(window.fbq){try{fbq('track','Lead',{content_name:SUBJECT});}catch(e){}}
     track('optin-success-which-anon-are-you','Confirmed opt-in: '+SUBJECT);
    }else{
     reveal('Your downloads are below, but we couldn’t save your email. You can try submitting the form again.');
     track('optin-fail-which-anon-are-you','Failed opt-in: '+SUBJECT);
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
 }
})();

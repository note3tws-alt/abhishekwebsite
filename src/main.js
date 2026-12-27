(function(){
  var doc=document;
  var SPA=doc.body.getAttribute('data-mode')==='spa';
  /* mobile menu */
  var nav=doc.querySelector('.nav'),mb=doc.querySelector('.menu-btn');
  var behind=[].slice.call(doc.querySelectorAll('#main,.foot-wrap'));
  function setMenu(o){
    if(!nav||!mb||nav.classList.contains('open')===o)return;
    nav.classList.toggle('open',o);mb.setAttribute('aria-expanded',o?'true':'false');mb.setAttribute('aria-label',o?'Close menu':'Menu');
    doc.documentElement.classList.toggle('menu-open',o);
    behind.forEach(function(n){n.inert=o;});   /* the menu covers the page, so keep focus out of what is underneath */
  }
  function closeMenu(){setMenu(false);}
  if(mb)mb.addEventListener('click',function(){setMenu(!nav.classList.contains('open'));});
  if(window.matchMedia){var wide=window.matchMedia('(min-width: 1021px)');if(wide.addEventListener)wide.addEventListener('change',closeMenu);}

  /* header gets a hairline once the page scrolls */
  var head=doc.querySelector('.site-head');
  if(head){var onS=function(){head.classList.toggle('scrolled',window.scrollY>8);};window.addEventListener('scroll',onS,{passive:true});onS();}
  /* close the mobile menu after picking a link, or with Escape */
  if(nav){nav.addEventListener('click',function(e){if(e.target.closest('a'))closeMenu();});}
  doc.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav&&nav.classList.contains('open')){closeMenu();mb.focus();}});

  /* reveal: blocks rise once as they enter the screen (.bz / .is-in in styles.css). The hero animates in CSS, so it never waits for this file */
  var reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var RV=['.sec-head>*','.split-head>*','.feat-vis','.feat-copy','.w-row','.story>*','.method li','.sg','.svc-cat>header','.svc-one','.logo-wall','.testi>*','.cl','.cv-row','.a-list a',
    '.cta-g>div','.cs-item>*','.part>*','.shot','.verdict>*','.chap>*','.quote blockquote','.tl','.rows>*','.xcell','.step','.job','.skill-list>div','.post-card','.faq-wrap>*','.ind-list a','.wm','.spot>*','.cs-next-g>*','.measure>*'];
  var GRID='.method,.cl-items,.xgrid,.steps,.post-grid,.gal,.clients,.testi';
  var io=null;
  function arm(el){el.classList.remove('is-in','done');if(io)io.observe(el);}
  if(!reduceMotion&&'IntersectionObserver' in window){
    io=new IntersectionObserver(function(es){
      es.forEach(function(en){
        if(!en.isIntersecting)return;
        var el=en.target;el.classList.add('is-in');io.unobserve(el);
        setTimeout(function(){el.classList.add('done');},1600);
      });
    },{threshold:.06,rootMargin:'0px 0px -5% 0px'});
    var counts=new Map();
    doc.querySelectorAll(RV.join(',')).forEach(function(el){
      if(el.classList.contains('bz'))return;
      var p=el.parentNode,i=counts.get(p)||0;counts.set(p,i+1);
      var grid=p.matches&&p.matches(GRID);
      var d=(grid?i%4:0)*0.07;
      el.style.setProperty('--d',d.toFixed(2)+'s');
      el.classList.add('bz');
      io.observe(el);
    });
  }
  doc.documentElement.classList.remove('rv-js');

  /* SPA routing on the hash */
  var shown=false;
  function show(){
    var id=(location.hash||'#home').slice(1);
    if(!doc.querySelector('[data-page="'+id+'"]')){if(shown)return;id='home';} /* unknown id after start = an in-page anchor */
    doc.querySelectorAll('[data-page]').forEach(function(s){
      var on=s.getAttribute('data-page')===id;
      s.hidden=!on;
      if(on){s.classList.remove('page-enter');void s.offsetWidth;s.classList.add('page-enter');}
    });
    doc.querySelectorAll('.nav a').forEach(function(a){
      if(a.getAttribute('data-nav')===id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
    });
    var tEl=doc.querySelector('[data-page="'+id+'"]');
    doc.title=(tEl&&tEl.getAttribute('data-title'))||'Abhishek Prakash';
    window.scrollTo(0,0);
    var pg=doc.querySelector('[data-page="'+id+'"]');
    if(pg&&io&&shown)pg.querySelectorAll('.bz').forEach(arm);
    shown=true;
    closeMenu();
  }
  if(SPA){window.addEventListener('hashchange',show);show();}
  else{
    var cur=doc.body.getAttribute('data-current');
    doc.querySelectorAll('.nav a').forEach(function(a){if(a.getAttribute('data-nav')===cur)a.setAttribute('aria-current','page');});
  }

  /* follower chart: the line draws once when it comes into view */
  if(!reduceMotion&&'IntersectionObserver' in window){
    var co=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('draw');co.unobserve(en.target);}});},{threshold:.35});
    doc.querySelectorAll('.plot').forEach(function(p){co.observe(p);});
  }

  /* gallery: open images larger in place, with previous / next. Without JavaScript the links open the image itself */
  var shots=[].slice.call(doc.querySelectorAll('[data-zoom]'));
  if(shots.length&&window.HTMLDialogElement){
    var dlg=doc.createElement('dialog'),at=0,set=[];
    dlg.className='zoom';dlg.setAttribute('aria-label','Image viewer');
    dlg.innerHTML='<img alt=""><div class="zoom-bar"><p aria-live="polite"></p><button type="button" data-z="-1" aria-label="Previous image">←</button><button type="button" data-z="1" aria-label="Next image">→</button><button type="button" data-z="0">Close</button></div>';
    doc.body.appendChild(dlg);
    var zi=dlg.querySelector('img'),zp=dlg.querySelector('p');
    var showShot=function(i){
      at=(i+set.length)%set.length;var a=set[at],im=a.querySelector('img'),cap=a.parentNode.querySelector('figcaption');
      zi.src=a.href;zi.alt=im.alt;zp.textContent=(cap?cap.textContent+' ':'')+(set.length>1?'('+(at+1)+' of '+set.length+')':'');
    };
    doc.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('[data-zoom]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;
      e.preventDefault();
      var g=a.closest('.gal,.site-pair');set=shots.filter(function(x){return x.closest('.gal,.site-pair')===g;});
      dlg.querySelectorAll('[data-z="-1"],[data-z="1"]').forEach(function(b){b.hidden=set.length<2;});
      showShot(set.indexOf(a));dlg.showModal();dlg.querySelector('[data-z="0"]').focus();
    });
    dlg.addEventListener('click',function(e){var b=e.target.closest('button');if(!b){if(e.target===zi||e.target===dlg)dlg.close();return;}var z=+b.getAttribute('data-z');if(z)showShot(at+z);else dlg.close();});
    dlg.addEventListener('keydown',function(e){if(set.length<2)return;if(e.key==='ArrowRight')showShot(at+1);else if(e.key==='ArrowLeft')showShot(at-1);});
  }

  /* copy buttons */
  doc.querySelectorAll('[data-copy]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var v=btn.getAttribute('data-copy'),old=btn.textContent;
      function done(){btn.textContent='Copied';setTimeout(function(){btn.textContent=old;},1600);}
      function fallback(){var el=btn.closest('.c-item');var t=el&&el.querySelector('.v');if(t){var r=doc.createRange();r.selectNodeContents(t);var s=window.getSelection();s.removeAllRanges();s.addRange(r);}btn.textContent='Selected';setTimeout(function(){btn.textContent=old;},1600);}
      try{navigator.clipboard.writeText(v).then(done,fallback);}catch(e){fallback();}
    });
  });


  /* analytics events (GA4; does nothing when the tag is not on the page). Names and set-up steps: docs/analytics.md */
  function track(name,params){
    params=params||{};params.page_path=location.pathname;params.journey=doc.documentElement.classList.contains('path-hire')?'hire':'business';
    try{if(typeof gtag==='function')gtag('event',name,params);}catch(e){}
  }
  doc.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    var h=a.getAttribute('href')||'',txt=(a.textContent||'').trim().slice(0,40);
    if(a.hasAttribute('data-cv'))track('cv_download',{link_text:txt});
    else if(h.indexOf('wa.me/')>-1||h.indexOf('api.whatsapp.com')>-1)track('whatsapp_click',{link_text:txt});
    else if(h.indexOf('tel:')===0)track('phone_click');
    else if(h.indexOf('mailto:')===0)track('email_click');
    else if(h.indexOf('linkedin.com/')>-1)track('linkedin_click',{link_text:txt});
  });
  var proj=location.pathname.match(/^\/case-studies\/([\w-]+)/);
  if(!SPA&&proj)track('portfolio_view',{project:proj[1].replace(/\.html$/,'')});

  /* contact page: show one enquiry form at a time (without JavaScript both are visible) */
  var ways=doc.querySelector('[data-ways]');
  if(ways){
    var pick=function(k){
      ways.querySelectorAll('[data-way]').forEach(function(w){w.setAttribute('aria-current',w.getAttribute('data-way')===k?'true':'false');});
      doc.documentElement.classList.toggle('path-hire',k==='career');
      try{sessionStorage.journey=k==='career'?'hire':'business';}catch(e){}
      ways.parentNode.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.getAttribute('data-panel')!==k;});
    };
    var fromHash=function(){var k=location.hash.slice(1);return k==='career'||k==='project'?k:'';};
    ways.addEventListener('click',function(e){
      var w=e.target.closest('[data-way]');if(!w)return;
      e.preventDefault();pick(w.getAttribute('data-way'));
      if(!SPA)history.replaceState(null,'','#'+w.getAttribute('data-way'));
    });
    pick(fromHash()||(doc.documentElement.classList.contains('path-hire')?'career':'project'));
    if(!SPA){
      window.addEventListener('hashchange',function(){var k=fromHash();if(k)pick(k);});
      if(fromHash())ways.scrollIntoView({behavior:'auto',block:'start'});
    }
  }

  /* phone action bar: steps aside while an enquiry form or the closing call to action is on screen */
  var bar=doc.querySelector('.bar');
  if(bar&&'IntersectionObserver' in window){
    var seen=[],bo=new IntersectionObserver(function(es){
      es.forEach(function(en){var i=seen.indexOf(en.target);if(en.isIntersecting&&i<0)seen.push(en.target);else if(!en.isIntersecting&&i>-1)seen.splice(i,1);});
      bar.classList.toggle('away',seen.length>0);
    });
    doc.querySelectorAll('.hero .btn-row,form[data-form],.cta').forEach(function(n){bo.observe(n);});
  }

  /* someone who comes from a service page gets that service ticked already */
  var SVC={'performance-marketing':'Meta Ads|Google Ads','meta-ads':'Meta Ads','google-ads':'Google Ads','lead-generation':'Lead generation','social-media-marketing':'Social media marketing','content-strategy':'Content and scripts','influencer-marketing':'Influencer marketing','seo':'SEO','website-optimisation':'Website or landing page','digital-marketing-consulting':'Consulting'};
  try{
    var rf=doc.referrer&&new URL(doc.referrer),sv=rf&&rf.origin===location.origin&&rf.pathname.match(/^\/services\/([\w-]+)/);
    if(sv&&SVC[sv[1]])SVC[sv[1]].split('|').forEach(function(v){var c=doc.querySelector('.picks input[value="'+v+'"]');if(c)c.checked=true;});
  }catch(e){}

  /* enquiry forms: validate, send to Netlify Forms, answer on the same page */
  var FORMS={
    'career-enquiry':{event:'career_enquiry_submit',ok:'Thank you, that’s sent.',next:'I’ll reply within 24 hours. If it’s urgent, call or message me on +971 58 861 5423.',subject:'Career enquiry'},
    'freelance-enquiry':{event:'freelance_enquiry_submit',ok:'Thank you, that’s sent.',next:'I’ll look at your business and reply within 24 hours. If you’d rather chat now, I’m on WhatsApp: +971 58 861 5423.',subject:'Project enquiry'}
  };
  var NEED={name:'Please add your name.',business:'Please add your business name.',company:'Please add the company name.',email:'Please add your email address.',position:'Please add the role.',message:'Please write a line or two.'};
  /* "email or WhatsApp": one of the two is enough */
  function checkEither(form){
    var fs=[].slice.call(form.querySelectorAll('[data-either]'));if(!fs.length)return null;
    var ins=fs.map(function(f){return f.querySelector('input');});
    if(ins.some(function(i){return i.value.trim();}))return null;
    fs[0].classList.add('bad');ins[0].setAttribute('aria-invalid','true');
    fs[0].querySelector('.err').textContent='Add an email or a WhatsApp number so I can reply.';
    return ins[0];
  }
  function check(inp){
    var v=inp.value.trim(),msg='';
    if(inp.required&&!v)msg=NEED[inp.name]||'Please fill this in.';
    else if(v&&inp.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))msg='That email doesn’t look right. It should be like name@company.com.';
    else if(v&&inp.type==='tel'&&(!/^[\d\s+().-]+$/.test(v)||v.replace(/\D/g,'').length<7))msg='That number doesn’t look right. It should be like +971 50 123 4567.';
    var f=inp.closest('.field'),err=f&&f.querySelector('.err');
    if(f&&err){f.classList.toggle('bad',!!msg);err.textContent=msg;}
    if(msg)inp.setAttribute('aria-invalid','true');else inp.removeAttribute('aria-invalid');
    return !msg;
  }
  function checkPicks(fs){
    var ok=!!fs.querySelector('input:checked');
    fs.classList.toggle('bad',!ok);fs.querySelector('.err').textContent=ok?'':'Pick at least one. “Not sure yet” is fine.';
    return ok;
  }
  doc.querySelectorAll('form[data-form]').forEach(function(form){
    var cfg=FORMS[form.getAttribute('data-form')],box=form.querySelector('[data-sent]'),btn=form.querySelector('[type=submit]'),label=btn.textContent;
    form.noValidate=true; /* our own messages; the browser's checks stay as the no-JavaScript fallback */
    if(form.elements.page){
      var from='';try{var u=new URL(doc.referrer);if(u.origin===location.origin)from=u.pathname;}catch(e){}
      form.elements.page.value=location.pathname+(from?' (came from '+from+')':'');
    }
    form.addEventListener('focusout',function(e){var f=e.target.closest('.field.bad');if(f&&e.target.matches('.field>input,.field>textarea')){check(e.target);if(f.hasAttribute('data-either'))checkEither(form);}});
    /* clear an error as soon as the answer is right, while typing. Waiting for focusout would move the button under the pointer and lose the click */
    form.addEventListener('input',function(e){var b=e.target.closest('.field.bad');if(b&&e.target.matches('.field>input,.field>textarea')){var v=e.target.value.trim();if(v&&(e.target.type!=='email'||/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))&&(e.target.type!=='tel'||v.replace(/\D/g,'').length>6))check(e.target);}
      if(e.target.closest('[data-either]')&&e.target.value)form.querySelectorAll('[data-either].bad').forEach(function(f){if(!f.contains(e.target)){check(f.querySelector('input'));}});});
    form.addEventListener('change',function(e){var fs=e.target.closest('.picks.bad');if(fs)checkPicks(fs);});
    function say(cls,title,text,links){
      box.className='sent '+cls;box.textContent='';
      var b=doc.createElement('b');b.textContent=title;var p=doc.createElement('p');p.textContent=text;box.appendChild(b);box.appendChild(p);
      if(links){var row=doc.createElement('div');row.className='btn-row';
        links.forEach(function(l){var a=doc.createElement('a');a.className='btn btn-sm '+l[2];a.href=l[1];a.textContent=l[0];if(l[1].indexOf('http')===0){a.target='_blank';a.rel='noopener';}row.appendChild(a);});box.appendChild(row);}
      box.hidden=false;box.focus();
    }
    function summary(){
      var out=[];new FormData(form).forEach(function(v,k){if(v&&['form-name','subject','page','bot-field'].indexOf(k)<0)out.push((k.charAt(0).toUpperCase()+k.slice(1)).replace('[]','').replace('-',' ')+': '+v);});
      return out.join('\n');
    }
    function direct(title,text){
      say('fail',title,text,[['Send by email','mailto:abhisheksayyy@gmail.com?subject='+encodeURIComponent(cfg.subject)+'&body='+encodeURIComponent(summary()),'btn-dark'],
        ['Send on WhatsApp','https://wa.me/971588615423?text='+encodeURIComponent(summary()),'btn-wa']]);
    }
    /* the same enquiry, sent from the visitor's own WhatsApp instead. Whatever has been filled in goes along; nothing is required */
    var ws=form.querySelector('[data-wa-send]');
    if(ws){
      ws.hidden=false;
      ws.addEventListener('click',function(){
        var hello=cfg.subject==='Career enquiry'?'Hi Abhishek, I’d like to talk about a role.':'Hi Abhishek, I’d like to discuss a project.',sum=summary();
        track('whatsapp_click',{link_text:'Send on WhatsApp instead'});
        window.open('https://wa.me/971588615423?text='+encodeURIComponent(hello+(sum?'\n\n'+sum:'')),'_blank','noopener');
      });
    }
    form.addEventListener('submit',function(e){
      e.preventDefault();
      if(btn.disabled)return;
      var bad=null;
      form.querySelectorAll('.field').forEach(function(f){
        var inp=f.querySelector('input,textarea,select'),ok=f.classList.contains('picks')?checkPicks(f):check(inp);
        if(!ok&&!bad)bad=inp;
      });
      var ei=checkEither(form);if(ei&&(!bad||bad.compareDocumentPosition(ei)&Node.DOCUMENT_POSITION_PRECEDING))bad=ei;
      if(bad){bad.focus();return;}
      if(SPA){direct('Your message is ready.','This is a preview, so send it directly:');return;}
      btn.disabled=true;btn.textContent='Sending…';box.hidden=true;
      fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()})
        .then(function(r){
          if(!r.ok)throw new Error(r.status);
          track(cfg.event);track('generate_lead',{method:form.getAttribute('data-form')});
          var pg=form.elements.page.value;form.reset();form.elements.page.value=pg;
          say('ok',cfg.ok,cfg.next);
        })
        .catch(function(){direct('That didn’t send.','Your details are still in the form. Try again, or send them to me directly:');})
        .then(function(){btn.disabled=false;btn.textContent=label;});
    });
  });

  var y=doc.querySelectorAll('[data-year]');y.forEach(function(n){n.textContent=new Date().getFullYear();});
})();

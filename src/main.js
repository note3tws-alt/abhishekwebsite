(function(){
  var doc=document;
  var SPA=doc.body.getAttribute('data-mode')==='spa';
  var TITLES={home:'Abhishek Prakash — Digital Marketing Specialist & Meta Ads Expert in Dubai',about:'About — Abhishek Prakash',services:'Services — Abhishek Prakash',clients:'Clients — Abhishek Prakash',kannur:'Digital Marketing Strategist in Kannur, Kerala — Abhishek Prakash',kozhikode:'Digital Marketing Strategist in Kozhikode (Calicut) — Abhishek Prakash',contact:'Contact — Abhishek Prakash'};

  /* image fallback: keep the designed art when a photo can't load */
  function guard(img){
    function drop(){img.remove();}
    if(img.complete&&img.naturalWidth===0){drop();return;}
    img.addEventListener('error',drop);
  }
  doc.querySelectorAll('.ph>img').forEach(guard);

  /* online logos (hosted site only): show the name if the image can't load */
  doc.querySelectorAll('.plate>img').forEach(function(img){
    if(img.src.indexOf('data:')===0)return;
    function fail(){img.remove();}
    img.addEventListener('error',fail);
    if(img.complete&&img.naturalWidth===0)fail();
  });

  /* mobile menu */
  var nav=doc.querySelector('.nav'),mb=doc.querySelector('.menu-btn');
  if(mb){mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false');});}
  function closeMenu(){if(nav){nav.classList.remove('open');}if(mb){mb.setAttribute('aria-expanded','false');}}

  /* header gets a hairline once the page scrolls */
  var head=doc.querySelector('.site-head');
  if(head){var onS=function(){head.classList.toggle('scrolled',window.scrollY>8);};window.addEventListener('scroll',onS,{passive:true});onS();}
  /* close the mobile menu after picking a link, or with Escape */
  if(nav){nav.addEventListener('click',function(e){if(e.target.closest('a'))closeMenu();});}
  doc.addEventListener('keydown',function(e){if(e.key==='Escape')closeMenu();});

  /* blur-to-focus reveal: blocks start blurred and sharpen as they enter the screen */
  var reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* the above-the-fold intro (hero copy, portrait, float cards, page heroes) animates in pure CSS, see styles.css "herorise" */
  var RV=['.split-head>*','.sec-head>*','.story-grid>*','.timeline li','.case-vis','.case-body','.webs-head','.svcg','.lw','.jr','.path','.svc-card','.ind','.rec-table>div','.cs-part','.xcell','.wm','.next-row','.svc-detail','.also','.step',
    '.faq-list','.faq-wrap .side','.social','.post-card','.spot-logo','.spot-copy>*','.ph-inner>*','.q-cols p','.c-item','.cta>div','.cs-vis','.web-frame','.edu'];
  var GRID='.paths,.svc-cards,.xgrid,.clients,.logo-wall,.socials,.q-cols,.steps,.post-grid,.svcg-list,.timeline,.cases';
  var io=null;
  function arm(el){el.classList.remove('is-in','done');if(io)io.observe(el);}
  if(!reduceMotion&&'IntersectionObserver' in window){
    io=new IntersectionObserver(function(es){
      es.forEach(function(en){
        if(!en.isIntersecting)return;
        var el=en.target;el.classList.add('is-in');io.unobserve(el);
        setTimeout(function(){el.classList.add('done');},1600);
      });
    },{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    var counts=new Map();
    doc.querySelectorAll(RV.join(',')).forEach(function(el){
      if(el.classList.contains('bz'))return;
      var p=el.parentNode,i=counts.get(p)||0;counts.set(p,i+1);
      var grid=p.matches&&p.matches(GRID);
      var d=(grid?i%4:Math.min(i,4))*0.08;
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
    doc.title=(tEl&&tEl.getAttribute('data-title'))||TITLES[id]||TITLES.home;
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

  /* service switcher on home */
  var SVC={
    meta:{t:'Facebook & Instagram Ads',tag:'Most requested',d:'Smart ad strategies that don’t just get clicks. They get results. I target the right audience, test, optimise and track every conversion to stretch your budget for maximum impact.',c:['Audience targeting','A/B testing','Budget optimisation','Conversion tracking','Content planning','Ad scripts & reels']},
    seo:{t:'SEO & Content Strategy',tag:'Organic growth',d:'Great content deserves to be found. Keyword research, on-page optimisation and performance tracking help your site climb the rankings and bring in the right kind of traffic.',c:['Keyword research','On-page optimisation','Content planning','Performance tracking','Search-friendly copy','Monthly reporting']},
    wp:{t:'WordPress Website Management',tag:'Websites',d:'Websites that look great and work smoothly. I customise themes, tune speed and keep your site user-friendly, mobile-ready and designed to convert.',c:['Theme customisation','Speed optimisation','Mobile-ready layouts','On-site SEO','Landing pages','Ongoing updates']},
    gads:{t:'Google Ads',tag:'High intent',d:'Ads that put your brand right where people are searching. Keyword research, ad copy, bidding strategy and tracking across Search, Display and YouTube.',c:['Search campaigns','Display campaigns','YouTube campaigns','Keyword research','Ad copywriting','Bidding strategy']}
  };
  var items=doc.querySelectorAll('.svc-item');
  items.forEach(function(b){
    b.addEventListener('click',function(){
      var k=b.getAttribute('data-svc'),s=SVC[k];if(!s)return;
      items.forEach(function(x){x.setAttribute('aria-selected',x===b?'true':'false');});
      var card=doc.querySelector('.feat-card');
      card.querySelector('[data-f="t"]').textContent=s.t;
      card.querySelector('[data-f="tag"]').textContent=s.tag;
      card.querySelector('[data-f="d"]').textContent=s.d;
      var ul=card.querySelector('[data-f="c"]');ul.innerHTML='';
      s.c.forEach(function(x){var li=doc.createElement('li');li.textContent=x;ul.appendChild(li);});
      card.classList.remove('page-enter');void card.offsetWidth;card.classList.add('page-enter');
    });
  });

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
    params=params||{};params.page_path=location.pathname;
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
      ways.parentNode.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.getAttribute('data-panel')!==k;});
    };
    var fromHash=function(){var k=location.hash.slice(1);return k==='career'||k==='project'?k:'';};
    ways.addEventListener('click',function(e){
      var w=e.target.closest('[data-way]');if(!w)return;
      e.preventDefault();pick(w.getAttribute('data-way'));
      if(!SPA)history.replaceState(null,'','#'+w.getAttribute('data-way'));
    });
    pick(fromHash()||'project');
    if(!SPA){
      window.addEventListener('hashchange',function(){var k=fromHash();if(k)pick(k);});
      if(fromHash())ways.scrollIntoView({behavior:'auto',block:'start'});
    }
  }

  /* enquiry forms: validate, send to Netlify Forms, answer on the same page */
  var FORMS={
    'career-enquiry':{event:'career_enquiry_submit',ok:'Thank you. Your career enquiry has been sent.',next:'I’ll reply within 24 hours. If it’s urgent, call or message me on +971 58 861 5423.',subject:'Career enquiry'},
    'freelance-enquiry':{event:'freelance_enquiry_submit',ok:'Thank you. Your project enquiry has been sent.',next:'I’ll read it, look at your business and reply within 24 hours.',subject:'Project enquiry'}
  };
  function check(inp){
    var v=inp.value.trim(),msg='';
    if(inp.required&&!v)msg='This field is required.';
    else if(v&&inp.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))msg='Enter a valid email address, like name@company.com.';
    else if(v&&inp.type==='tel'&&(!/^[\d\s+().-]+$/.test(v)||v.replace(/\D/g,'').length<7))msg='Enter a valid phone number, like +971 50 123 4567.';
    var f=inp.closest('.field'),err=f&&f.querySelector('.err');
    if(f&&err){f.classList.toggle('bad',!!msg);err.textContent=msg;}
    if(msg)inp.setAttribute('aria-invalid','true');else inp.removeAttribute('aria-invalid');
    return !msg;
  }
  function checkPicks(fs){
    var ok=!!fs.querySelector('input:checked');
    fs.classList.toggle('bad',!ok);fs.querySelector('.err').textContent=ok?'':'Choose at least one service.';
    return ok;
  }
  doc.querySelectorAll('form[data-form]').forEach(function(form){
    var cfg=FORMS[form.getAttribute('data-form')],box=form.querySelector('[data-sent]'),btn=form.querySelector('[type=submit]'),label=btn.textContent;
    form.noValidate=true; /* our own messages; the browser's checks stay as the no-JavaScript fallback */
    if(form.elements.page){
      var from='';try{var u=new URL(doc.referrer);if(u.origin===location.origin)from=u.pathname;}catch(e){}
      form.elements.page.value=location.pathname+(from?' (came from '+from+')':'');
    }
    form.addEventListener('focusout',function(e){if(e.target.closest('.field.bad')&&e.target.matches('.field>input,.field>textarea'))check(e.target);});
    form.addEventListener('change',function(e){var fs=e.target.closest('.picks.bad');if(fs)checkPicks(fs);});
    function say(cls,title,text,links){
      box.className='sent '+cls;box.textContent='';
      var b=doc.createElement('b');b.textContent=title;var p=doc.createElement('p');p.textContent=text;box.appendChild(b);box.appendChild(p);
      if(links){var row=doc.createElement('div');row.className='btn-row';
        links.forEach(function(l){var a=doc.createElement('a');a.className='btn btn-sm '+l[2];a.href=l[1];a.textContent=l[0];if(l[1].indexOf('http')===0){a.target='_blank';a.rel='noopener';}row.appendChild(a);});box.appendChild(row);}
      box.hidden=false;box.focus();
    }
    function summary(){
      var out=[];new FormData(form).forEach(function(v,k){if(v&&['form-name','subject','page','bot-field'].indexOf(k)<0)out.push(k.replace('[]','')+': '+v);});
      return out.join('\n');
    }
    function direct(title,text){
      say('fail',title,text,[['Send by email','mailto:abhisheksayyy@gmail.com?subject='+encodeURIComponent(cfg.subject)+'&body='+encodeURIComponent(summary()),'btn-dark'],
        ['Send on WhatsApp','https://wa.me/971588615423?text='+encodeURIComponent(summary()),'btn-wa']]);
    }
    form.addEventListener('submit',function(e){
      e.preventDefault();
      if(btn.disabled)return;
      var bad=null;
      form.querySelectorAll('.field').forEach(function(f){
        var inp=f.querySelector('input,textarea,select'),ok=f.classList.contains('picks')?checkPicks(f):check(inp);
        if(!ok&&!bad)bad=inp;
      });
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

  /* count up the achievement numbers once they scroll into view */
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function countUp(el){
    var end=parseFloat(el.getAttribute('data-count')),dec=+(el.getAttribute('data-dec')||0),t0=null,dur=1100;
    function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);el.textContent=(end*e).toFixed(dec);if(k<1)requestAnimationFrame(step);else el.textContent=end.toFixed(dec);}
    requestAnimationFrame(step);
  }
  if(!reduce&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.querySelectorAll('[data-count]').forEach(countUp);io.unobserve(en.target);}});},{threshold:.4});
    doc.querySelectorAll('.results').forEach(function(r){io.observe(r);});
  }

  var y=doc.querySelectorAll('[data-year]');y.forEach(function(n){n.textContent=new Date().getFullYear();});
})();

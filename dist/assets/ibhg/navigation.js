(() => {
  const toggle = document.querySelector('#nav-toggle');
  const nav = document.querySelector('#nav');
  const groups = Array.from(nav.querySelectorAll('details'));
  const small = matchMedia('(max-width: 1150px)');
  const closeGroups = except => groups.forEach(g => { if (g !== except) g.open = false; });
  const menu = show => {
    const restoreFocus = !show && small.matches && nav.contains(document.activeElement);
    toggle.setAttribute('aria-expanded', String(show));
    toggle.setAttribute('aria-label', show ? 'Close navigation' : 'Open navigation');
    document.body.classList.toggle('menu-on', show);
    if (!show) closeGroups();
    if (restoreFocus) toggle.focus({preventScroll:true});
  };
  toggle.addEventListener('click', () => menu(!document.body.classList.contains('menu-on')));
  small.addEventListener('change', () => {
    const focusOnToggle = document.activeElement === toggle;
    menu(false);
    if (!small.matches && focusOnToggle) nav.querySelector('summary, a[href]')?.focus({preventScroll:true});
  });
  groups.forEach(group => {
    group.addEventListener('toggle', () => { if (group.open) closeGroups(group); });
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const group = groups.find(g => g.open);
    if (group) { closeGroups(); group.querySelector('summary').focus(); }
    else if (document.body.classList.contains('menu-on')) {menu(false); toggle.focus();}
  });
  document.addEventListener('click', e => {
    if (e.target.closest('a') || !e.target.closest('.nav-bar')) menu(false);
    else if (!e.target.closest('.navgroup')) closeGroups();
  });
  document.addEventListener('focusin', e => {
    if (!e.target.closest('.nav-bar')) menu(false);
    else if (!small.matches) closeGroups(e.target.closest('.navgroup'));
  });
  const officeRows=[...document.querySelectorAll('.office-list .office')];
  const points=[...document.querySelectorAll('.map-marker')];
  const locator=document.querySelector('.locator');
  const syncMap=()=>{
    for (const point of points) {
      const expanded=document.getElementById(point.getAttribute('aria-controls')).open;
      point.setAttribute('aria-expanded',String(expanded));
    }
  };
  const openOffice=(office,fromMap=false)=>{
    for (const row of officeRows) row.open=row===office;
    syncMap();
    const section=locator.getBoundingClientRect();
    const row=office.getBoundingClientRect();
    if (matchMedia('(max-width: 850px)').matches) {
      if (!fromMap || row.bottom > window.innerHeight || row.top<10) office.scrollIntoView({block:'center'});
    } else if (!fromMap || section.top<120 || section.bottom>window.innerHeight) {
      locator.scrollIntoView({block:'start'});
    }
  };
  for (const row of officeRows) {
    row.addEventListener('toggle',()=>{
      if (row.open) {
        for (const other of officeRows) if (other!==row) other.open=false;
      }
      syncMap();
    });
  }
  for(const point of [...points,...document.querySelectorAll('.cities a')]){
    point.addEventListener('click',event=>{
      if(event.metaKey||event.ctrlKey||event.altKey||event.shiftKey)return;
      const dest=document.getElementById(point.hash.substring(1));
      if(!dest)return;
      event.preventDefault();
      openOffice(dest,point.classList.contains('map-marker'));
      dest.querySelector('summary').focus({preventScroll:true});
    });
  }
  syncMap();
  const showTarget = () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.matches('.office')) openOffice(target);
    else if (target?.matches('details')) target.open = true;
  };
  const topicChoice=document.getElementById('topic-choice');
  if(topicChoice){
    topicChoice.parentElement.hidden=false;
    topicChoice.addEventListener('change',()=>{
      const heading=document.getElementById(topicChoice.value);
      if(!heading)return;
      heading.tabIndex=-1;
      location.hash=heading.id;
      heading.focus({preventScroll:true});
      heading.scrollIntoView({block:'start'});
      topicChoice.value='';
    });
  }
  addEventListener('hashchange', showTarget);
  showTarget();
})();
// Keep provider referrals beside Careers, with space for the existing links on narrow screens.
(() => {
  const careers = document.querySelector('.utility .jobs');
  if (!careers) return;

  const mobileLinks = document.querySelector('#nav .mobile-links');
  const narrow = matchMedia('(max-width: 480px)');
  const referrals = document.createElement('a');
  referrals.href = '/refer-a-patient';
  referrals.innerHTML = '<svg class="ui i-patient" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M16 7.5a4 4 0 1 1-8 0 4 4 0 0 1 8 0M4.5 21v-1.8a5 5 0 0 1 5-5h5a5 5 0 0 1 5 5V21Z"/></svg>Referrals';

  function positionLink() {
    if (narrow.matches && mobileLinks) mobileLinks.insertBefore(referrals, mobileLinks.querySelector('.call'));
    else careers.before(referrals);
  }

  narrow.addEventListener('change', positionLink);
  positionLink();
})();

(() => {
  const here = location.pathname.replace(/\/$/,'');
  document.querySelectorAll('.mast a').forEach(a => {
    if (a.origin === location.origin && a.pathname.replace(/\/$/,'') === here && !a.hash) a.setAttribute('aria-current','page');
  });
  const terms = ['BCBS', 'Aetna', 'Optum', 'Cigna', 'Advocate', 'Prime Healthcare', 'Guidehealth', 'Ascension', 'Loyola', 'Trinity Health', 'EHP', 'Oak West'];
  const search = document.getElementById('insurance-query');
  if (!search) {
    document.querySelectorAll('.insure .logos a').forEach((a,i) => {
      if (terms[i] && terms[i] !== 'Trinity Health') a.href='/insurances-accepted/?plan='+encodeURIComponent(terms[i]);
    });
    return;
  }
  const groups = [...document.querySelectorAll('#hmo details')];
  const plans = [...document.querySelectorAll('.plan-list li')];
  const status = document.getElementById('plan-status');
  const normalize = s => s.toLowerCase().replace(/[^a-z0-9]/g,'')
    .replace(/universityofchicago|uofchicago|uofc/g,'uchicago')
    .replace(/bluecross(?:and)?(?:blueshield)?(?:ofillinois|il)?|blueshield|bcbsil/g,'bcbs')
    .replace(/(?:hmo)?sites?(?:number|no)?(?=\d)/g,'').replace(/^0+(?=\d)/,'');
  const logos = document.querySelector('.plans .logos');
  const clear = document.createElement('button');
  clear.type = 'button';
  clear.className = 'reset-search';
  clear.textContent = 'Clear';
  clear.setAttribute('aria-label','Clear insurance search');
  search.after(clear);
  function choose(term) {
    search.value = term;
    filterPlans();
    search.focus({preventScroll:true});
    search.scrollIntoView({block:'center'});
  }
  clear.addEventListener('click',()=>choose(''));
  const partners=document.querySelector('.partner-list');
  document.querySelectorAll('.plans .logos a').forEach((a,i) => {
    a.setAttribute('aria-label', terms[i]==='Trinity Health' ? 'Check Trinity Health coverage' : 'Show ' + terms[i] + ' plans');
    a.href = '?plan='+encodeURIComponent(terms[i]);
    a.addEventListener('click',event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      choose(terms[i]);
    });
  });
  function filterPlans() {
    const q = normalize(search.value);
    const phrase = search.value.toLowerCase()
      .replace(/\bbcbs\s+(?:il|illinois)\b/g,'bcbs')
      .replace(/blue\s*cross\s*(?:and\s*|&\s*)?(?:blue\s*shield\s*)?(?:of\s*illinois|il)?/g,'bcbs ')
      .replace(/(?:university\s+of\s+chicago|u\s+of\s+c(?:hicago)?|u\s+chicago)/g,'uchicago')
      .replace(/(?:hmo\s*)?site(?:s)?(?:\s*(?:number|no))?\s*#?\s*(?=\d)/g,' ');
    const tokens = phrase.split(/\s+/).filter(Boolean).map(normalize).filter(v=>v && !['site','sites','no','number','plan'].includes(v));
    logos.hidden = !!q;
    if (partners) partners.hidden=!!q;
    clear.hidden = !search.value;
    const matches = text => {
      const target = normalize(text);
      const words=normalize(text.replace(/\bSite\s*#?\s*0+(?=\d)/ig,''));
      // Match numeric site codes as complete numbers, including optional leading zeros.
      if (tokens.some(t=>/^\d{2,}$/.test(t))) {
        const codes = (text.match(/\d+/g)||[]).map(normalize);
        return tokens.every(t=>/^\d+$/.test(t) ? codes.includes(t) : target.includes(t));
      }
      return target.includes(q) || words.includes(q) || !!tokens.length && tokens.every(t=>target.includes(t)||words.includes(t));
    };
    let count = 0;
    plans.forEach(el => {
      el.hidden = !matches(el.textContent);
      if (!el.hidden) count++;
    });
    document.getElementById('networks').hidden = !count;
    let found = 0, sitesShown = 0;
    groups.forEach(el => {
      const groupName = el.querySelector('summary').textContent;
      const sites = [...el.querySelectorAll('li')];
      sites.forEach(site => {
        site.hidden = !matches('BCBS HMO '+groupName+' '+site.textContent);
        if(!site.hidden) sitesShown++;
      });
      el.hidden = sites.every(site => site.hidden);
      el.open = !!q && !el.hidden && !['bcbs','hmo','bcbshmo'].includes(q);
      if (!el.hidden) found++;
    });
    document.getElementById('hmo').hidden = !found;
    const summary=[];
    if(count)summary.push(count+(count===1?' plan':' plans'));
    if(found)summary.push(sitesShown+(sitesShown===1?' HMO listing':' HMO listings'));
    status.textContent = !q ? '' : summary.length ? summary.join(' and ')+' found' :
      q.startsWith('trinity') ? 'For Trinity Health, call ' : 'No match in this list. Call ';
    if (q && !summary.length) {
      const tel=document.createElement('a');
      tel.href='tel:+18473299210';
      tel.textContent='(847) 329-9210';
      status.append(tel,' to check your plan.');
    }
    if (location.search.includes('plan=') && search.value!==new URLSearchParams(location.search).get('plan')) history.replaceState(null,'',location.pathname);
  }
  document.querySelector('.insurance-search').hidden = false;
  const choice = new URLSearchParams(location.search).get('plan');
  if (choice && (terms.includes(choice) || /^0?\d{2,3}$/.test(choice))) search.value=choice;
  search.addEventListener('input', filterPlans);
  search.addEventListener('keydown',event=>{ if(event.key==='Escape')choose(''); });
  filterPlans();
})();

// Keep the complete resource list available without JavaScript.
(() => {
  const compact=matchMedia('(max-width: 735px)');
  const topics=[...document.querySelectorAll('.foot-topic')].map((topic,i)=>{
    const head=topic.querySelector('h2');
    const items=topic.querySelector('.foot-items');
    const title=head.textContent;
    const button=document.createElement('button');
    button.type='button';
    button.textContent=title;
    items.id='footer-topic-'+i;
    button.setAttribute('aria-controls',items.id);
    let expanded=false;
    const expand=show=>{
      expanded=show;
      items.hidden=!show;
      button.setAttribute('aria-expanded',String(show));
    };
    button.addEventListener('click',()=>expand(!expanded));
    return ()=>{
      if(compact.matches){
        head.replaceChildren(button);
        // A width change must not hide the resource someone is using.
        expand(expanded || items.contains(document.activeElement));
      }else{
        const focusOnButton=document.activeElement===button;
        head.textContent=title;
        items.hidden=false;
        if(focusOnButton) items.querySelector('a[href]')?.focus({preventScroll:true});
      }
    };
  });
  const refresh=()=>topics.forEach(update=>update());
  compact.addEventListener('change',refresh);
  refresh();
})();

// Preserve native calling and provide a useful fallback on desktop computers.
(() => {
  const desktop = matchMedia('(any-hover: hover) and (any-pointer: fine)');
  const phone = 'tel:+18473299210';
  const number = '(847) 329-9210';
  const help = 'If your calling app does not open, dial this number on your phone or copy it to your calling app.';
  let notice, title, numberDisplay, message, copy, opener, displayVersion = 0;
  function dismiss() {
    if (!notice || notice.hidden) return;
    const restoreFocus = notice.contains(document.activeElement);
    notice.hidden = true;
    if (restoreFocus && opener?.isConnected) opener.focus({preventScroll:true});
  }
  function show(trigger, faxNumber) {
    if (!notice) {
      notice = document.createElement('aside');
      notice.className = 'call-help';
      notice.setAttribute('aria-labelledby','call-help-title');
      title = document.createElement('h2');
      title.id = 'call-help-title';
      numberDisplay = document.createElement('div');
      message = document.createElement('p');
      message.setAttribute('role','status');
      message.setAttribute('aria-live','polite');
      copy = document.createElement('button');
      copy.type = 'button';
      copy.className = 'call-help-copy';
      copy.textContent = 'Copy number';
      copy.addEventListener('click',async () => {
        const displayedNumber = numberDisplay.firstElementChild;
        const isFax = displayedNumber.tagName === 'SPAN';
        const version = displayVersion;
        copy.disabled = true;
        try {
          await navigator.clipboard.writeText(displayedNumber.textContent);
          if (version !== displayVersion) return;
          message.textContent = isFax
            ? 'Fax number copied.'
            : 'Phone number copied. You can paste it into your calling app.';
          copy.textContent = 'Copied';
        } catch {
          if (version !== displayVersion) return;
          message.textContent = isFax
            ? 'Select the fax number above to copy it.'
            : 'Select the number above to copy it, or dial it on your phone.';
        } finally {
          if (version === displayVersion) copy.disabled = false;
        }
      });
      const close = document.createElement('button');
      close.type = 'button';
      close.className = 'call-help-close';
      close.setAttribute('aria-label','Close call help');
      close.textContent = '\u00d7';
      close.addEventListener('click',dismiss);
      notice.append(title,numberDisplay,message,copy,close);
      document.body.append(notice);
    }
    if (!notice.contains(trigger)) opener = trigger;
    displayVersion += 1;
    title.textContent = faxNumber ? 'Fax number' : 'Call our office';
    const displayedNumber = document.createElement(faxNumber ? 'span' : 'a');
    displayedNumber.className = 'call-help-number';
    displayedNumber.textContent = faxNumber || number;
    if (!faxNumber) displayedNumber.href = phone;
    numberDisplay.replaceChildren(displayedNumber);
    message.textContent = faxNumber ? '' : help;
    copy.textContent = 'Copy number';
    copy.disabled = false;
    notice.hidden = false;
  }
  document.addEventListener('click',event => {
    if (event.defaultPrevented || event.button !== 0) return;
    const faxButton = event.target.closest?.('.fax-number-button');
    if (faxButton) {
      show(faxButton, faxButton.querySelector('[data-fax-number]').textContent);
      copy.focus({preventScroll:true});
      return;
    }
    if (!desktop.matches || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
    const link = event.target.closest?.('a[href="tel:+18473299210"]');
    if (link) {
      show(link); // Do not cancel or replace the native tel: navigation.
      if (event.detail === 0) copy.focus({preventScroll:true});
    }
  });
  document.addEventListener('keydown',event => {
    if (event.key === 'Escape') dismiss();
  });
  desktop.addEventListener('change',() => {
    if (!desktop.matches && numberDisplay?.firstElementChild?.tagName === 'A') dismiss();
  });
})();

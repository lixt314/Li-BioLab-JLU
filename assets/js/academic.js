(() => {
  'use strict';
  const root = document.documentElement;
  const languageButton = document.querySelector('[data-language-toggle]');
  const menuButton = document.querySelector('[data-menu-toggle]');
  const nav = document.querySelector('.main-nav');
  let language = 'en';
  try { language = localStorage.getItem('li-lab-language') === 'zh' ? 'zh' : 'en'; } catch (_) {}
  const applyLanguage = (lang) => {
    language = lang;
    root.lang = lang === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-en][data-zh]').forEach(element => {
      element.textContent = element.dataset[lang];
    });
    document.querySelectorAll('[data-placeholder-en]').forEach(element => {
      element.placeholder = element.dataset[lang === 'zh' ? 'placeholderZh' : 'placeholderEn'];
    });
    if (languageButton) {
      languageButton.textContent = lang === 'en' ? '中文' : 'EN';
      languageButton.setAttribute('aria-label', lang === 'en' ? '切换到中文' : 'Switch to English');
    }
    if (menuButton) menuButton.setAttribute('aria-label', lang === 'en' ? 'Toggle navigation' : '展开或收起导航');
    if (document.body.dataset.titleEn) document.title = document.body.dataset[lang === 'zh' ? 'titleZh' : 'titleEn'];
    try { localStorage.setItem('li-lab-language', lang); } catch (_) {}
    updateResults();
  };
  languageButton?.addEventListener('click', () => applyLanguage(language === 'en' ? 'zh' : 'en'));
  menuButton?.addEventListener('click', () => {
    const expanded = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!expanded));
    nav.dataset.open = String(!expanded);
  });
  nav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    menuButton?.setAttribute('aria-expanded', 'false');
    nav.dataset.open = 'false';
  }));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && nav?.dataset.open === 'true') {
      menuButton?.setAttribute('aria-expanded', 'false');
      nav.dataset.open = 'false';
      menuButton?.focus();
    }
  });
  const publications = Array.from(document.querySelectorAll('.publication[data-area]'));
  const search = document.querySelector('#publication-search');
  const year = document.querySelector('#publication-year');
  const chips = Array.from(document.querySelectorAll('[data-area-filter]'));
  const count = document.querySelector('[data-result-count]');
  const empty = document.querySelector('[data-no-results]');
  let area = 'all';
  function updateResults() {
    if (!publications.length) return;
    const query = (search?.value || '').trim().toLocaleLowerCase();
    const selectedYear = year?.value || 'all';
    const words = query.split(/\s+/).filter(Boolean);
    let visible = 0;
    publications.forEach(article => {
      const match = (area === 'all' || article.dataset.area === area) &&
        (selectedYear === 'all' || article.dataset.year === selectedYear) &&
        words.every(word => article.dataset.search.includes(word));
      article.hidden = !match;
      if (match) visible++;
    });
    if (count) count.textContent = language === 'zh' ? `显示 ${visible} / ${publications.length} 篇论文` : `Showing ${visible} of ${publications.length} publications`;
    if (empty) empty.hidden = visible !== 0;
    chips.forEach(chip => chip.setAttribute('aria-pressed', String(chip.dataset.areaFilter === area)));
  }
  function syncFilterUrl() {
    try {
      const url = new URL(location.href);
      if (area === 'all') url.searchParams.delete('area'); else url.searchParams.set('area', area);
      history.replaceState(null, '', url);
    } catch (_) {}
  }
  if (publications.length) {
    const requestedArea = new URLSearchParams(location.search).get('area');
    if (chips.some(chip => chip.dataset.areaFilter === requestedArea)) area = requestedArea;
    search?.addEventListener('input', updateResults);
    year?.addEventListener('change', updateResults);
    chips.forEach(chip => chip.addEventListener('click', () => {
      area = chip.dataset.areaFilter;
      updateResults();
      syncFilterUrl();
    }));
    document.querySelector('[data-reset-filters]')?.addEventListener('click', () => {
      area = 'all';
      if (search) search.value = '';
      if (year) year.value = 'all';
      updateResults();
      syncFilterUrl();
      search?.focus();
    });
    window.addEventListener('pageshow', updateResults);
  }
  applyLanguage(language);
})();

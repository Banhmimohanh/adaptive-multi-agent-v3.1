/* Local-only interactions. No analytics, dependencies, remote code or model calls. */
(() => {
  'use strict';
  const root = document.documentElement;
  const translatable = [...document.querySelectorAll('[data-en]')];
  for (const element of translatable) element.dataset.vi = element.textContent;
  const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
  const save = (key, value) => { try { localStorage.setItem(key, value); } catch { /* optional preference */ } };
  let language = read('ama-language') === 'en' ? 'en' : 'vi';
  let theme = read('ama-theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  if (!['dark', 'light'].includes(theme)) theme = 'light';
  const languageButton = document.getElementById('language');
  const search = document.getElementById('search');
  const sections = [...document.querySelectorAll('.searchable')];
  const navLinks = [...document.querySelectorAll('.sidebar nav a')];
  const sidebar = document.getElementById('sidebar');
  const menu = document.getElementById('menu');
  function closeMenu() { sidebar.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }
  function filter() {
    const term = search.value.trim().toLocaleLowerCase(language);
    let visible = 0;
    for (const section of sections) {
      const show = !term || section.textContent.toLocaleLowerCase(language).includes(term);
      section.hidden = !show;
      const link = navLinks.find(link => link.hash === '#' + section.id);
      if (link) link.hidden = !show;
      if (show) visible++;
    }
    document.getElementById('search-status').textContent = term
      ? (language === 'vi' ? `${visible} mục phù hợp` : `${visible} matching sections`) : '';
  }
  function setLanguage(next) {
    language = next;
    root.lang = next;
    for (const element of translatable) element.textContent = element.dataset[next];
    languageButton.textContent = next === 'vi' ? 'EN' : 'VI';
    languageButton.setAttribute('aria-label', next === 'vi' ? 'Switch language to English' : 'Chuyển sang tiếng Việt');
    search.placeholder = next === 'vi' ? 'Cài đặt, SWARM, fallback…' : 'Installation, SWARM, fallback…';
    document.title = next === 'vi' ? 'AMA — Hướng dẫn sử dụng Adaptive Multi-Agent' : 'AMA — Adaptive Multi-Agent usage guide';
    document.getElementById('theme').setAttribute('aria-label', next === 'vi' ? 'Đổi giao diện sáng/tối' : 'Switch color theme');
    save('ama-language', next);
    filter();
  }
  setLanguage(language);
  root.dataset.theme = theme;
  languageButton.addEventListener('click', () => setLanguage(language === 'vi' ? 'en' : 'vi'));
  document.getElementById('theme').addEventListener('click', () => {
    theme = root.dataset.theme === 'light' ? 'dark' : 'light'; root.dataset.theme = theme; save('ama-theme', theme);
  });
  menu.addEventListener('click', () => { const open = sidebar.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open)); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') closeMenu(); });
  search.addEventListener('input', filter);
  for (const link of navLinks) link.addEventListener('click', () => {
    for (const item of navLinks) item.classList.toggle('active', item === link);
    closeMenu();
  });
  const scripts = {
    windows: 'git clone https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo.git\ncd adaptive-multi-agent-v3.2-omo\npython scripts/install_skill.py --project .',
    unix: 'git clone https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo.git\ncd adaptive-multi-agent-v3.2-omo\npython3 scripts/install_skill.py --project .'
  };
  for (const button of document.querySelectorAll('[data-platform]')) button.addEventListener('click', () => {
    for (const other of document.querySelectorAll('[data-platform]')) {
      const selected = other === button; other.classList.toggle('active', selected); other.setAttribute('aria-pressed', String(selected));
    }
    document.getElementById('install-code').textContent = scripts[button.dataset.platform];
  });
  let toastTimer;
  function toast(message) { const box = document.getElementById('toast'); box.textContent = message; box.classList.add('show'); clearTimeout(toastTimer); toastTimer = setTimeout(() => box.classList.remove('show'), 2500); }
  for (const button of document.querySelectorAll('[data-copy]')) button.addEventListener('click', async () => {
    const element = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(element.textContent);
      toast(language === 'vi' ? 'Đã sao chép. Dán vào terminal hoặc OpenCode.' : 'Copied. Paste into your terminal or OpenCode.');
    } catch {
      const selection = getSelection(); const range = document.createRange(); range.selectNodeContents(element); selection.removeAllRanges(); selection.addRange(range);
      toast(language === 'vi' ? 'Đã chọn nội dung. Nhấn Ctrl+C hoặc ⌘C để sao chép.' : 'Text selected. Press Ctrl+C or ⌘C to copy.');
    }
  });
  const factors = ['complexity', 'uncertainty', 'dependencies', 'consequence', 'verification'];
  const weights = [30, 25, 15, 20, 10];
  function updateEffort() {
    const score = Math.round(factors.reduce((sum, id, i) => {
      const input = document.getElementById(id); input.nextElementSibling.value = input.value; return sum + Number(input.value) * weights[i];
    }, 0) / 4);
    const effective = document.getElementById('critical').checked ? Math.max(score, 65) : score;
    const effort = effective < 20 ? 'minimal' : effective < 40 ? 'low' : effective < 65 ? 'medium' : effective < 85 ? 'high' : 'maximum';
    document.getElementById('effort-score').replaceChildren(String(score), Object.assign(document.createElement('span'), { textContent: '/100' }));
    document.getElementById('effort-band').textContent = effort;
  }
  for (const id of [...factors, 'critical']) document.getElementById(id).addEventListener('input', updateEffort);
  updateEffort();
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) if (entry.isIntersecting) for (const link of navLinks) link.classList.toggle('active', link.hash === '#' + entry.target.id);
    }, { rootMargin: '-90px 0px -65% 0px', threshold: 0 });
    sections.forEach(section => observer.observe(section));
  }
})();

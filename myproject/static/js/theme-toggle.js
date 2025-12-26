/* Theme toggle: persist selection in localStorage and update UI */
(function(){
  try{
    const toggle = document.getElementById('theme-toggle');
    const docEl = document.documentElement;
    if(!toggle) return;

    function setTheme(theme){
      docEl.setAttribute('data-theme', theme);
      localStorage.setItem('sms-theme', theme);
      // Forest-themed icons: pine for dark, sun for light
      toggle.textContent = theme === 'dark' ? '🌲' : '☀️';
      toggle.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
      toggle.setAttribute('title', theme === 'dark' ? 'Switch to light forest theme' : 'Switch to dark forest theme');

      // Update meta theme-color to match current background variable (helps mobile UI)
      try{
        const meta = document.querySelector('meta[name="theme-color"]');
        if(meta){
          const bg = getComputedStyle(docEl).getPropertyValue('--bg').trim();
          if(bg) meta.setAttribute('content', bg.replace(/\s+/g, ''));
        }
      }catch(e){/* ignore */}
    }

    const saved = localStorage.getItem('sms-theme');
    if(saved){
      setTheme(saved);
    } else {
      const prefersLight = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches;
      setTheme(prefersLight ? 'light' : 'dark');
    }

    toggle.addEventListener('click', function(){
      const current = docEl.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
      setTheme(current === 'dark' ? 'light' : 'dark');
    });
  }catch(e){
    console && console.error && console.error('Theme toggle failed', e);
  }
})();

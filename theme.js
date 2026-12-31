// Loaded in the <head> of every page, so a saved dark mode applies before the page is drawn.
try {
  if (localStorage.getItem('theme') === 'dark') document.documentElement.classList.add('dark');
} catch {}

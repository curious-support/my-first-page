const menu = document.getElementById('menu'), nav = document.getElementById('nav'), theme = document.getElementById('theme');

const setMenu = open => {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', open);
  menu.textContent = open ? 'Close' : 'Menu';
};
const menuOpen = () => nav.classList.contains('open');
menu.addEventListener('click', () => setMenu(!menuOpen()));
nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menuOpen()) { setMenu(false); menu.focus(); }
});
document.addEventListener('click', e => {
  if (menuOpen() && !nav.contains(e.target) && !menu.contains(e.target)) setMenu(false);
});

const showTheme = () => {
  const dark = document.documentElement.classList.contains('dark');
  theme.setAttribute('aria-pressed', dark);
  theme.textContent = dark ? 'Light mode' : 'Dark mode';
};
theme.addEventListener('click', () => {
  const dark = document.documentElement.classList.toggle('dark');
  try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch {}
  showTheme();
});
showTheme();

const form = document.getElementById('form'), status = document.getElementById('status');
form.addEventListener('submit', e => {
  e.preventDefault();
  const name = form.elements.name.value.trim(), email = form.elements.email.value.trim();
  const say = (text, kind) => { status.textContent = text; status.className = kind; };
  if (!name) return say('Please enter your name.', 'error');
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return say('Please enter a valid email address.', 'error');
  if (!form.elements.message.value.trim()) return say('Please enter a message.', 'error');
  say('Thanks, ' + name + '. Your message is ready.', 'ok');
  form.reset();
});

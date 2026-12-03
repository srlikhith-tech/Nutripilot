const $ = id => document.getElementById(id);
const post = (url, body) => fetch(url, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body||{})}).then(r => r.json());

$('tg').onclick = () => {
  const h = document.documentElement, n = h.dataset.theme === 'dark' ? 'light' : 'dark';
  h.dataset.theme = n; $('tg').textContent = n === 'dark' ? '☀️' : '🌙';
  post('/settings/theme', {theme: n});
};

// Water page / dashboard
async function water(d){ const r = await post('/water/add/' + d); ['w','wc'].forEach(i => $(i) && ($(i).textContent = r.glasses)); if ($('drops')) drops(r.glasses); }
function drops(n){ const g = +$('drops').dataset.goal; $('drops').textContent = '💧'.repeat(Math.min(n,g)) + '○'.repeat(Math.max(0,g-n)); }

// Agent chat
function add(t, c){ const d = document.createElement('div'); d.className = 'b ' + c; d.textContent = t; $('ch').appendChild(d); $('ch').scrollTop = 1e9; return d; }
async function send(q){ const i = $('in'); q = q || i.value.trim(); if(!q) return; i.value = ''; add(q,'u'); const l = add('…','a'); l.textContent = (await post('/agent/chat',{message:q})).reply; }

// Food log autofill
if ($('fn')) $('fn').addEventListener('input', () => { const f = window.FOODS.find(x => x.name === $('fn').value); if (f){ $('k').value=f.kcal; $('p').value=f.p; $('c').value=f.c; $('f').value=f.f; } });

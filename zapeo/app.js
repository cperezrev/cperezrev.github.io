import * as store from './lib/store.js';
import { parseBackup } from './lib/backup.js';
import { hostOf } from './lib/xtream.js';
import { runDiagnostic } from './lib/diagnostic.js';

const $ = (id) => document.getElementById(id);

/** State: {profiles: [{id, name, url, …}], current: id}. A pasted list becomes the single profile "Zapeo". */
let state = null;

function currentProfile() {
  return state && (state.profiles.find((p) => p.id === state.current) || state.profiles[0]);
}

function say(text, cls = '') {
  const s = $('status');
  s.textContent = text || '';
  s.className = cls;
}

function render() {
  const p = currentProfile();
  const has = p && p.url;
  $('setup').hidden = !!has;
  $('home').hidden = !has;
  if (!has) return;
  $('who').textContent = p.name;
  $('list-host').textContent = `Lista en ${hostOf(p.url)}`;
  const many = state.profiles.length > 1;
  $('profile-label').hidden = $('profile-select').hidden = !many;
  if (many) {
    $('profile-select').replaceChildren(...state.profiles.map((q) => {
      const o = document.createElement('option');
      o.value = q.id;
      o.textContent = q.name;
      o.selected = q.id === state.current;
      return o;
    }));
  }
}

async function save(next) {
  state = next;
  await store.set('state', state);
  render();
}

function probeVideo(url) {
  return new Promise((resolve) => {
    const v = document.createElement('video');
    v.muted = true;
    v.playsInline = true;
    v.preload = 'metadata';
    let done = false;
    const finish = (res) => {
      if (done) return;
      done = true;
      clearTimeout(timer);
      v.removeAttribute('src');
      v.load();
      resolve(res);
    };
    const timer = setTimeout(() => finish({ ok: false, detail: 'sin respuesta en 12 s' }), 12000);
    v.addEventListener('loadedmetadata', () => finish({ ok: true, detail: v.videoWidth ? `${v.videoWidth}x${v.videoHeight}` : 'audio' }));
    v.addEventListener('error', () => finish({ ok: false, detail: `error ${v.error ? v.error.code : '?'}` }));
    v.src = url;
    v.load();
  });
}

function addLine(level, text) {
  const li = document.createElement('li');
  li.className = level;
  li.textContent = text;
  $('log').append(li);
}

$('url-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const url = $('url').value.trim();
  try {
    new URL(url);
  } catch {
    say('Esa dirección no es válida.', 'err');
    return;
  }
  $('url').value = '';
  say('');
  await save({ current: 'p1', profiles: [{ id: 'p1', name: 'Zapeo', url, datos: {}, posiciones: {}, pistas: {} }] });
});

$('backup').addEventListener('change', async (e) => {
  const file = e.target.files[0];
  e.target.value = '';
  if (!file) return;
  try {
    const b = parseBackup(await file.text());
    await save(b);
    say(b.profiles.some((p) => p.url) ? 'Copia importada.' : 'Copia importada, pero ningún perfil tiene lista.',
      b.profiles.some((p) => p.url) ? 'msg' : 'err');
  } catch (err) {
    say(err.message, 'err');
  }
});

$('profile-select').addEventListener('change', (e) => save({ ...state, current: e.target.value }));

$('run-diag').addEventListener('click', async () => {
  const p = currentProfile();
  const btn = $('run-diag');
  btn.disabled = true;
  $('log').replaceChildren();
  try {
    await runDiagnostic(p.url, addLine, {
      fetch: (u, o) => fetch(u, o),
      pageProtocol: location.protocol,
      canPlay: (t) => document.createElement('video').canPlayType(t),
      probeVideo,
    });
  } catch {
    addLine('bad', 'El diagnóstico se ha interrumpido.');
  }
  btn.disabled = false;
});

$('change').addEventListener('click', () => {
  const p = currentProfile();
  save({ ...state, profiles: state.profiles.map((q) => (q.id === p.id ? { ...q, url: null } : q)) });
  $('log').replaceChildren();
});

$('wipe').addEventListener('click', async () => {
  if (!confirm('¿Borrar la lista y los datos de este iPhone?')) return;
  await store.clear();
  state = null;
  $('log').replaceChildren();
  say('Datos borrados.', 'msg');
  render();
});

(async () => {
  state = (await store.get('state')) || null;
  if (!state) state = { current: 'p1', profiles: [{ id: 'p1', name: 'Zapeo', url: null, datos: {}, posiciones: {}, pistas: {} }] };
  render();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
})();

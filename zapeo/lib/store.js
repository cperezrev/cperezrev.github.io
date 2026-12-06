/** Tiny key-value store on IndexedDB (falls back to localStorage). Everything stays in this browser. */
const DB = 'zapeo';
const TABLE = 'kv';

function open() {
  return new Promise((resolve, reject) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => r.result.createObjectStore(TABLE);
    r.onsuccess = () => resolve(r.result);
    r.onerror = () => reject(r.error);
  });
}

async function withStore(mode, fn) {
  const db = await open();
  return new Promise((resolve, reject) => {
    const tx = db.transaction(TABLE, mode);
    const req = fn(tx.objectStore(TABLE));
    tx.oncomplete = () => resolve(req && req.result);
    tx.onerror = () => reject(tx.error);
  });
}

export async function get(key) {
  try {
    return await withStore('readonly', (s) => s.get(key));
  } catch {
    const v = localStorage.getItem('zapeo:' + key);
    return v ? JSON.parse(v) : undefined;
  }
}

export async function set(key, value) {
  try {
    await withStore('readwrite', (s) => s.put(value, key));
  } catch {
    localStorage.setItem('zapeo:' + key, JSON.stringify(value));
  }
}

export async function clear() {
  try {
    await withStore('readwrite', (s) => s.clear());
  } catch {
    // ignore: nothing stored there
  }
  for (const k of Object.keys(localStorage)) if (k.startsWith('zapeo:')) localStorage.removeItem(k);
}

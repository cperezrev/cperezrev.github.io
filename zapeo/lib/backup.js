export const BACKUP_VERSION = 1;

/**
 * Reads a backup made by the TV (Backup.java). Returns `{current, profiles: [{id, name, url, datos, posiciones,
 * pistas}]}`. Throws an Error with a message for the user if the file is not valid.
 */
export function parseBackup(text) {
  const bad = () => new Error('Ese archivo no es una copia de Zapeo válida.');
  let root;
  try {
    root = JSON.parse(text);
  } catch {
    throw bad();
  }
  if (!root || root.app !== 'zapeo' || !Array.isArray(root.perfiles) || root.perfiles.length === 0) throw bad();
  if ((root.version | 0) > BACKUP_VERSION) throw new Error('La copia es de una versión más nueva de Zapeo.');
  const ids = new Set();
  const profiles = root.perfiles.map((p) => {
    if (!p || typeof p.id !== 'string' || !p.id || ids.has(p.id)) throw bad();
    ids.add(p.id);
    const datos = p.datos && typeof p.datos === 'object' ? p.datos : {};
    const url = typeof datos.url === 'string' && datos.url ? datos.url : null;
    if (url && !/^https?:\/\//i.test(url)) throw bad();
    return {
      id: p.id,
      name: String(p.nombre ?? '').trim() || p.id,
      url,
      datos,
      posiciones: p.posiciones && typeof p.posiciones === 'object' ? p.posiciones : {},
      pistas: p.pistas && typeof p.pistas === 'object' ? p.pistas : {},
    };
  });
  const current = ids.has(root.actual) ? root.actual : profiles[0].id;
  return { current, profiles };
}

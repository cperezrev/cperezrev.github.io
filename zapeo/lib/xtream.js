/** Xtream Codes account derived from a `.../get.php?username=..&password=..` list URL (like XtreamAccount.java). */
export function accountFromPlaylistUrl(url) {
  try {
    const u = new URL(url);
    if (!u.pathname.endsWith('/get.php')) return null;
    const user = u.searchParams.get('username');
    const pass = u.searchParams.get('password');
    if (!user || !pass) return null;
    return { base: u.origin + u.pathname.slice(0, -'/get.php'.length), user, pass };
  } catch {
    return null;
  }
}

export function apiUrl(acc, action, params = {}) {
  const q = new URLSearchParams({ username: acc.user, password: acc.pass });
  if (action) q.set('action', action);
  for (const [k, v] of Object.entries(params)) q.set(k, String(v));
  return `${acc.base}/player_api.php?${q}`;
}

export function movieUrl(acc, id, ext) {
  return `${acc.base}/movie/${encodeURIComponent(acc.user)}/${encodeURIComponent(acc.pass)}/${id}.${ext}`;
}

/** The same stream with another container, e.g. `.../123.ts` → `.../123.m3u8`. */
export function withExtension(url, ext) {
  return url.replace(/\.[A-Za-z0-9]{2,5}(?=$|[?#])/, `.${ext}`);
}

/** Lower-case extension of the URL path (`ts`, `m3u8`, `mp4`, `mkv`…), or '' if none. */
export function formatOf(url) {
  try {
    const m = new URL(url).pathname.match(/\.([A-Za-z0-9]{2,5})$/);
    return m ? m[1].toLowerCase() : '';
  } catch {
    return '';
  }
}

/** Host (and port) only: addresses carry the provider credentials and are never shown. */
export function hostOf(url) {
  try {
    return new URL(url).host;
  } catch {
    return '';
  }
}

export function isHttps(url) {
  try {
    return new URL(url).protocol === 'https:';
  } catch {
    return false;
  }
}

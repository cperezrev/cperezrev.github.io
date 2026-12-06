const ATTR = /([\w-]+)="([^"]*)"/g;

/** Parses an M3U list into `{name, group, logo, tvgId, url}` entries, in file order. */
export function parseM3u(text) {
  const out = [];
  let cur = null;
  for (const raw of text.split(/\r?\n/)) {
    const line = raw.trim();
    if (!line) continue;
    if (line.startsWith('#EXTINF')) {
      cur = parseInfo(line);
    } else if (line.startsWith('#')) {
      continue;
    } else if (cur) {
      cur.url = line;
      out.push(cur);
      cur = null;
    }
  }
  return out;
}

function parseInfo(line) {
  const rest = line.slice(line.indexOf(':') + 1);
  const attrs = {};
  for (const m of rest.matchAll(ATTR)) attrs[m[1].toLowerCase()] = m[2];
  const bare = rest.replace(ATTR, '');
  const comma = bare.indexOf(',');
  return {
    name: (comma >= 0 ? bare.slice(comma + 1) : '').trim(),
    group: attrs['group-title'] || '',
    logo: attrs['tvg-logo'] || '',
    tvgId: attrs['tvg-id'] || '',
    url: '',
  };
}

import { parseM3u } from './m3u.js';
import { accountFromPlaylistUrl, apiUrl, movieUrl, withExtension, formatOf, hostOf, isHttps } from './xtream.js';

/** `{ts: 3, m3u8: 1}` → "ts ×3, m3u8 ×1" */
function histogram(items) {
  const n = {};
  for (const f of items) n[f || '?'] = (n[f || '?'] || 0) + 1;
  return Object.entries(n)
    .sort((a, b) => b[1] - a[1])
    .map(([k, v]) => `${k} ×${v}`)
    .join(', ');
}

/**
 * Checks, from this phone, whether the provider can be used by a web page. `report(level, text)` receives
 * 'ok' | 'warn' | 'bad' | 'info' lines. Lines never contain the list address or the credentials.
 * `env`: {fetch, pageProtocol, canPlay(type) → '', 'maybe' or 'probably', probeVideo(url) → {ok, detail}}.
 */
export async function runDiagnostic(listUrl, report, env) {
  const host = hostOf(listUrl);
  report(env.pageProtocol === 'https:' ? 'ok' : 'warn', env.pageProtocol === 'https:'
    ? 'La página va por https.' : 'La página no va por https: Safari no dejará instalarla ni usar la mayoría de funciones.');
  if (isHttps(listUrl)) {
    report('ok', `El proveedor (${host}) sirve por https.`);
  } else {
    report('bad', `El proveedor (${host}) va por http: Safari bloquea el contenido sin cifrar dentro de una página https.`);
  }

  let channels = [];
  try {
    const r = await env.fetch(listUrl, { cache: 'no-store' });
    if (!r.ok) {
      report('bad', `La lista responde con error ${r.status}.`);
    } else {
      channels = parseM3u(await r.text());
      report('ok', `La lista se descarga desde el navegador (CORS correcto): ${channels.length} entradas.`);
    }
  } catch {
    report('bad', 'No se pudo descargar la lista desde el navegador: el proveedor no permite CORS, está sin https o no hay red.');
  }
  const live = channels.filter((c) => !/\/(movie|series)\//.test(c.url));
  if (live.length) {
    report('info', `Formatos de los canales: ${histogram(live.slice(0, 300).map((c) => formatOf(c.url)))}.`);
  }

  const acc = accountFromPlaylistUrl(listUrl);
  let vodSample = null;
  if (acc) {
    try {
      const info = await (await env.fetch(apiUrl(acc), { cache: 'no-store' })).json();
      const formats = info?.user_info?.allowed_output_formats;
      report('ok', `La API Xtream responde (CORS correcto)${formats ? `; formatos de directo permitidos: ${formats.join(', ')}` : ''}.`);
      try {
        const cats = await (await env.fetch(apiUrl(acc, 'get_vod_categories'))).json();
        const first = Array.isArray(cats) && cats[0];
        if (first) {
          const vod = await (await env.fetch(apiUrl(acc, 'get_vod_streams', { category_id: first.category_id }))).json();
          if (Array.isArray(vod) && vod.length) {
            report('info', `Contenedores de las películas: ${histogram(vod.slice(0, 100).map((v) => v.container_extension))}.`);
            vodSample = vod.find((v) => v.container_extension === 'mp4') || vod[0];
          }
        }
      } catch {
        report('warn', 'No se pudo leer el catálogo de películas.');
      }
    } catch {
      report('bad', 'La API Xtream no responde desde el navegador (CORS o red).');
    }
  } else if (channels.length) {
    report('info', 'La lista no es de un servidor Xtream: solo se podrán ver canales (sin películas ni series).');
  }

  report('info', `Este navegador: HLS ${env.canPlay('application/vnd.apple.mpegurl') || 'no'}, ` +
    `MP4 H.264 ${env.canPlay('video/mp4; codecs="avc1.640028,mp4a.40.2"') || 'no'}, ` +
    `HEVC ${env.canPlay('video/mp4; codecs="hvc1.1.6.L120.90"') || 'no'}.`);

  if (live.length) {
    const url = live[0].url;
    const own = formatOf(url);
    const candidates = [[own || 'tal cual', url]];
    if (own !== 'm3u8') candidates.push(['m3u8', withExtension(url, 'm3u8')]);
    for (const [label, u] of candidates) {
      const res = await env.probeVideo(u);
      report(res.ok ? 'ok' : 'bad', `Primer canal como ${label}: ${res.ok ? 'reproduce' : 'no reproduce'} (${res.detail}).`);
    }
  }
  if (acc && vodSample) {
    const res = await env.probeVideo(movieUrl(acc, vodSample.stream_id, vodSample.container_extension));
    report(res.ok ? 'ok' : 'bad', `Una película (${vodSample.container_extension}): ${res.ok ? 'reproduce' : 'no reproduce'} (${res.detail}).`);
  }
  report('info', 'Diagnóstico terminado.');
}

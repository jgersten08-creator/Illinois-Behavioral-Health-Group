#!/usr/bin/env node
/**
 * Serve this portable capture while retaining the original public URLs.
 * No third-party packages, external requests, or form processing.
 * Importing this module does not start a server.
 */
import http from 'node:http';
import { createReadStream } from 'node:fs';
import { readFile, realpath, stat } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const projectDirectory = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

const MIME_TYPES = new Map(Object.entries({
  '.html': 'text/html; charset=utf-8',
  '.htm': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.map': 'application/json; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.ico': 'image/x-icon',
  '.bmp': 'image/bmp',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf',
  '.otf': 'font/otf',
  '.eot': 'application/vnd.ms-fontobject',
  '.pdf': 'application/pdf',
  '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  '.xls': 'application/vnd.ms-excel',
  '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  '.doc': 'application/msword',
  '.zip': 'application/zip',
  '.mp4': 'video/mp4',
  '.webm': 'video/webm',
  '.mp3': 'audio/mpeg',
  '.wav': 'audio/wav',
  '.wasm': 'application/wasm',
}));

/** Validate the raw path before a URL parser can remove dot segments. */
export function normalizePath(rawPath) {
  if (typeof rawPath !== 'string' || !rawPath.startsWith('/') || rawPath.startsWith('//')) {
    throw new Error('Invalid request path');
  }
  let decoded;
  try {
    decoded = decodeURIComponent(rawPath);
  } catch {
    throw new Error('Invalid path encoding');
  }
  if (/[\\\x00-\x1f\x7f]/.test(decoded)) throw new Error('Invalid path character');
  const segments = decoded.split('/');
  if (segments.some(segment => segment === '.' || segment === '..')) {
    throw new Error('Path traversal is not allowed');
  }
  // Reject nested dot/separator escapes instead of decoding a second time.
  if (/%(?:2e|2f|5c|00)/i.test(decoded)) throw new Error('Nested path encoding is not allowed');
  return decoded === '/' ? '/' : decoded.replace(/\/+$/, '');
}

function normalizedBlogQuery(search) {
  const query = new URLSearchParams(search);
  const authors = query.getAll('authors');
  const categories = query.getAll('categories');
  const pages = query.getAll('page');
  if ([authors, categories, pages].some(values => new Set(values).size > 1)) return null;
  const pageText = pages[0] || '1';
  if (!/^\d+$/.test(pageText)) return null;
  const page = Number(pageText);
  if (!Number.isSafeInteger(page) || page < 1) return null;
  const normalized = new URLSearchParams();
  if (authors[0]) normalized.set('authors', authors[0]);
  if (categories[0]) normalized.set('categories', categories[0]);
  if (page > 1) normalized.set('page', String(page));
  return normalized.toString();
}

/** Page 1, reordered parameters, and tracking parameters share a route key. */
export function routeKey(pathname, search = '') {
  const normalized = normalizePath(pathname);
  if (normalized !== '/blog') return normalized;
  const query = normalizedBlogQuery(search);
  return query === null ? null : normalized + (query ? '?' + query : '');
}

export function routeKeyFromSource(sourceUrl) {
  const source = new URL(sourceUrl);
  return routeKey(source.pathname, source.search);
}

function safeOutputPath(output) {
  if (typeof output !== 'string' || !output || path.isAbsolute(output) || output.includes('\\')) {
    throw new Error('Manifest output must be a relative file path');
  }
  const pieces = output.split('/');
  if (pieces.some(piece => !piece || piece === '.' || piece === '..' || piece.startsWith('.'))) {
    throw new Error('Unsafe manifest output path');
  }
  return output;
}

/** Accept provenance/pages.json as an array, or { pages: [...] }. */
export function createRouteMap(manifest) {
  const pages = Array.isArray(manifest) ? manifest : manifest?.pages;
  if (!Array.isArray(pages)) throw new Error('The page manifest must contain an array of pages');
  const routes = new Map();
  for (const page of pages) {
    if (!page || typeof page.source_url !== 'string') throw new Error('A page has no source_url');
    const key = routeKeyFromSource(page.source_url);
    if (key === null) throw new Error('Invalid blog query in the page manifest');
    const output = safeOutputPath(page.output);
    if (routes.has(key) && routes.get(key) !== output) {
      throw new Error('Conflicting outputs for page route: ' + key);
    }
    routes.set(key, output);
  }
  return routes;
}

/** Pure routing function. It performs no file reads or network activity. */
export function resolveTarget(requestTarget, routes) {
  if (typeof requestTarget !== 'string' || requestTarget.includes('#')) {
    return { status: 400 };
  }
  const question = requestTarget.indexOf('?');
  const rawPath = question === -1 ? requestTarget : requestTarget.slice(0, question);
  const search = question === -1 ? '' : requestTarget.slice(question + 1);
  let pathname;
  let key;
  try {
    pathname = normalizePath(rawPath);
    key = routeKey(rawPath, search);
  } catch {
    return { status: 400 };
  }
  if (pathname.split('/').some(segment => segment.startsWith('.'))) return { status: 404 };
  if (key !== null && routes.has(key)) {
    return { status: 200, relativePath: routes.get(key), fromManifest: true };
  }
  // A missing blog filter/page must never silently return the first page.
  if (pathname === '/blog') return { status: 404 };
  // Only real files or directory index.html files will pass the disk check.
  // There is deliberately no single-page-app / homepage fallback.
  return { status: 200, relativePath: pathname.slice(1) || 'index.html', fromManifest: false };
}

function isWithin(root, candidate) {
  const relative = path.relative(root, candidate);
  return relative === '' || (!relative.startsWith('..' + path.sep) && relative !== '..' && !path.isAbsolute(relative));
}

async function publishedFile(root, relativePath) {
  let candidate = path.resolve(root, relativePath);
  if (!isWithin(root, candidate)) return null;
  try {
    let info = await stat(candidate);
    if (info.isDirectory()) candidate = path.join(candidate, 'index.html');
    // Symlinks may only lead to files inside the selected publication root.
    candidate = await realpath(candidate);
    if (!isWithin(root, candidate)) return null;
    info = await stat(candidate);
    return info.isFile() ? { filename: candidate, info } : null;
  } catch (error) {
    if (['ENOENT', 'ENOTDIR', 'EACCES', 'EPERM', 'ELOOP'].includes(error.code)) return null;
    throw error;
  }
}

function replyText(request, response, status, text, extraHeaders = {}) {
  const body = text + '\n';
  response.writeHead(status, {
    'Content-Type': 'text/plain; charset=utf-8',
    'Content-Length': Buffer.byteLength(body),
    'X-Content-Type-Options': 'nosniff',
    'Cache-Control': 'no-store',
    ...extraHeaders,
  });
  response.end(request.method === 'HEAD' ? undefined : body);
}

function replyFile(request, response, file, status = 200) {
  const extension = path.extname(file.filename).toLowerCase();
  response.writeHead(status, {
    'Content-Type': MIME_TYPES.get(extension) || 'application/octet-stream',
    'Content-Length': file.info.size,
    'Last-Modified': file.info.mtime.toUTCString(),
    'X-Content-Type-Options': 'nosniff',
    'Cache-Control': status !== 200 ? 'no-store' : ['.html', '.htm'].includes(extension) ? 'no-cache' : 'public, max-age=3600',
  });
  if (request.method === 'HEAD') {
    response.end();
    return;
  }
  const stream = createReadStream(file.filename);
  stream.on('error', error => response.destroy(error));
  response.on('close', () => stream.destroy());
  stream.pipe(response);
}

async function replyNotFound(request, response, directory) {
  const customPage = await publishedFile(directory, '404.html');
  if (customPage) replyFile(request, response, customPage, 404);
  else replyText(request, response, 404, 'Not found');
}

/** Return a server object; the caller decides whether and where to listen. */
export function createPortableServer({ directory, routes }) {
  return http.createServer(async (request, response) => {
    if (request.method !== 'GET' && request.method !== 'HEAD') {
      replyText(request, response, 405, 'Method not allowed', { Allow: 'GET, HEAD' });
      return;
    }
    const result = resolveTarget(request.url, routes);
    try {
      if (result.status === 404) {
        await replyNotFound(request, response, directory);
        return;
      }
      if (result.status !== 200) {
        replyText(request, response, result.status, 'Bad request');
        return;
      }
      const file = await publishedFile(directory, result.relativePath);
      if (!file) {
        await replyNotFound(request, response, directory);
        return;
      }
      replyFile(request, response, file);
    } catch (error) {
      console.error('Unable to serve a published file:', error.message);
      if (!response.headersSent) replyText(request, response, 500, 'Internal server error');
      else response.destroy();
    }
  });
}

export function parseOptions(args) {
  const options = {
    directory: path.join(projectDirectory, 'dist'),
    manifest: null,
    host: '127.0.0.1',
    port: 8000,
    help: false,
  };
  for (let index = 0; index < args.length; index += 1) {
    const flag = args[index];
    if (flag === '--help' || flag === '-h') { options.help = true; continue; }
    if (!['--directory', '--manifest', '--host', '--port'].includes(flag)) {
      throw new Error('Unknown option: ' + flag);
    }
    const value = args[++index];
    if (!value || value.startsWith('--')) throw new Error('Missing value for ' + flag);
    if (flag === '--directory') options.directory = path.resolve(value);
    if (flag === '--manifest') options.manifest = path.resolve(value);
    if (flag === '--host') options.host = value;
    if (flag === '--port') {
      if (!/^\d+$/.test(value) || Number(value) > 65535) throw new Error('Port must be an integer from 0 to 65535');
      options.port = Number(value);
    }
  }
  if (!options.manifest) options.manifest = path.join(path.dirname(options.directory), 'provenance', 'pages.json');
  return options;
}

async function main() {
  const options = parseOptions(process.argv.slice(2));
  if (options.help) {
    console.log(`Usage: node scripts/serve.mjs [options]

  --directory PATH  Published files; defaults to this project's dist directory
  --manifest PATH   Page URL map; defaults to ../provenance/pages.json beside it
  --port NUMBER     Listening port; default 8000
  --host ADDRESS    Listening address; default 127.0.0.1
  --help            Show this help

Serve original page paths and blog query URLs with HTTP 200.
GET and HEAD only. Forms require their own separately configured service.
Use your hosting provider's HTTPS reverse proxy for a public deployment.`);
    return;
  }
  const directory = await realpath(options.directory);
  if (!(await stat(directory)).isDirectory()) throw new Error('Publication root is not a directory');
  const routes = createRouteMap(JSON.parse(await readFile(options.manifest, 'utf8')));
  const server = createPortableServer({ directory, routes });
  server.on('error', error => {
    console.error('Server error:', error.message);
    process.exitCode = 1;
  });
  server.listen(options.port, options.host, () => {
    const bound = server.address();
    const hostname = options.host.includes(':') ? '[' + options.host + ']' : options.host;
    console.log(`Serving ${routes.size} original page routes at http://${hostname}:${bound.port}`);
    console.log(`Publication directory: ${directory}`);
    console.log(`Page manifest: ${options.manifest}`);
  });
  for (const signal of ['SIGINT', 'SIGTERM']) {
    process.once(signal, () => server.close(() => { process.exitCode = 0; }));
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch(error => {
    console.error('Could not start the portable server:', error.message);
    process.exitCode = 1;
  });
}

#!/usr/bin/env node
// Requiere Playwright con Chromium. Las capturas sirven para la revisión humana.
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { nombreModulo } = require('./identidad.cjs');

const [lesson, output] = process.argv.slice(2);
if (!lesson || !output || process.argv.length !== 4) {
  console.error('Uso: node scripts/revisar.cjs <carpeta-de-clase> <directorio-temporal>');
  process.exit(2);
}
const sizes = [[1280, 720], [1920, 1080], [390, 844], [768, 1024]];
const problems = new Set();

// Se ejecuta en Chromium. Mide líneas de texto, no el tamaño de los fondos,
// las sombras o los adornos que pueden prolongarse fuera del encuadre.
function inspect(slide, { first, title, moduleName }) {
  const issues = new Set();
  const visible = element => element.checkVisibility({ opacityProperty: true, visibilityProperty: true });
  // El diseño puede repartir el título en varios renglones o cambiar la caja tipográfica.
  const normalize = value => value.normalize('NFC').toLowerCase().replace(/\s+/g, '');
  const header = [...slide.querySelectorAll('header')].find(visible);
  if (first) {
    if (header) issues.add('La portada tiene encabezado');
    const heading = slide.querySelector('h1');
    if (!heading || !visible(heading) || !heading.innerText.trim()) {
      issues.add('Falta el título de la portada');
    } else if (normalize(heading.innerText) !== normalize(title)) {
      issues.add('El título de la portada difiere de leccion.md');
    }
  } else if (!header) {
    issues.add('Falta el encabezado');
  } else if (!normalize(header.innerText).includes(normalize(title))) {
    issues.add('El encabezado no contiene el título de leccion.md');
  }
  const context = first ? slide : header;
  if (moduleName && context && !normalize(context.innerText).includes(normalize(moduleName))) {
    issues.add('Falta el nombre del módulo de TEMARIO.md');
  }

  const walker = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  const landscape = innerWidth > innerHeight;
  const tolerance = 2;
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const el = node.parentElement;
    const text = node.data.trim();
    if (!text || !visible(el) || el.closest('style, script, title, desc, defs, .sr-only, .visually-hidden, [aria-hidden="true"]')) continue;
    range.selectNodeContents(node);
    const lines = [...range.getClientRects()].filter(rect => rect.width && rect.height);
    let left = 0, right = innerWidth, top = 0, bottom = landscape ? innerHeight : Infinity;
    for (let box = el; box; box = box.parentElement) {
      const style = getComputedStyle(box);
      const bounds = box.getBoundingClientRect();
      if (style.overflowX !== 'visible') {
        left = Math.max(left, bounds.left);
        right = Math.min(right, bounds.right);
      }
      const canScroll = !landscape && /auto|scroll/.test(style.overflowY);
      if (!canScroll && style.overflowY !== 'visible') {
        top = Math.max(top, bounds.top);
        bottom = Math.min(bottom, bounds.bottom);
      }
      if (box === slide) break;
    }
    if (lines.some(r => r.left < left - tolerance || r.right > right + tolerance ||
                        r.top < top - tolerance || r.bottom > bottom + tolerance)) {
      issues.add('Posible recorte de «' + text.slice(0, 60) + '»');
    }
  }
  return [...issues];
}

async function review(browser, url, title, moduleName, width, height) {
  const page = await browser.newPage({
    viewport: { width, height }, offline: true, reducedMotion: 'reduce'
  });
  const directory = path.resolve(output, String(width));
  const size = width + '×' + height;
  const report = message => problems.add(size + ' · ' + message);
  page.on('pageerror', err => report(err.message));
  page.on('request', request => {
    const src = request.url().split('#')[0];
    if (src !== url && !/^(data|blob):/.test(src)) report('Recurso externo ' + src);
  });
  try {
    await page.goto(url);
    await page.evaluate(() => document.fonts.ready);
    const ids = await page.locator('.slide').evaluateAll(items => items.map(item => item.id));
    if (!ids.length || ids.some(id => !id || /[\\/]/.test(id)) || new Set(ids).size !== ids.length) {
      throw new Error('Cada .slide necesita un id único y válido para el nombre de captura');
    }
    fs.mkdirSync(directory, { recursive: true });
    async function expectSlide(id) {
      try {
        await page.waitForFunction(expected => {
          const active = [...document.querySelectorAll('.slide')].filter(s =>
            s.checkVisibility({ opacityProperty: true, visibilityProperty: true }) &&
            s.getBoundingClientRect().right > 0 && s.getBoundingClientRect().left < innerWidth &&
            s.getBoundingClientRect().bottom > 0 && s.getBoundingClientRect().top < innerHeight
          );
          return active.length === 1 && active[0].id === expected;
        }, id, { timeout: 2500 });
      } catch {
        throw new Error('No se mostró la escena «' + id + '» al recorrer la presentación');
      }
    }
    for (const [index, id] of ids.entries()) {
      if (index) await page.keyboard.press('ArrowRight');
      await expectSlide(id);
      const slide = page.locator('.slide').nth(index);
      const issues = await slide.evaluate(inspect, { first: index === 0, title, moduleName });
      for (const issue of issues) report(id + ' · ' + issue);
      await page.screenshot({ path: path.join(directory, id + '.png'), animations: 'disabled' });
    }
    for (const id of ids.slice(0, -1).reverse()) {
      await page.keyboard.press('ArrowLeft');
      await expectSlide(id);
    }
    console.log(size + ' · ' + ids.length + ' escenas · ' + directory);
  } finally {
    await page.close();
  }
}

async function main() {
  const file = fs.realpathSync(path.join(lesson, 'maestro', 'presentacion.html'));
  const entry = fs.readFileSync(path.join(lesson, 'alumno', 'leccion.md'), 'utf8');
  const title = entry.match(/^#[ \t]+(.+)$/m)?.[1].trim();
  if (!title) throw new Error('Falta el título principal en leccion.md');
  const moduleName = nombreModulo(lesson);
  const { chromium } = require('playwright');
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH });
  try {
    for (const [width, height] of sizes) {
      await review(browser, pathToFileURL(file).href, title, moduleName, width, height);
    }
  } finally {
    await browser.close();
  }
  if (problems.size) {
    for (const message of problems) console.error(message);
    process.exitCode = 1;
  }
  console.log('Revisa las capturas y el movimiento original para evaluar la legibilidad y los posibles solapamientos.');
}

main().catch(error => {
  console.error(error.code === 'MODULE_NOT_FOUND'
    ? 'Falta Playwright. Usa una instalación local o indica su directorio de módulos con NODE_PATH.'
    : error.message);
  process.exitCode = 1;
});

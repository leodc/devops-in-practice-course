// Los nombres y estilos se incorporan al HTML al componerlo. La presentación funciona sin el repositorio.
const { readFileSync } = require('node:fs');
const { basename, dirname, join, resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

const leer = ruta => readFileSync(ruta, 'utf8');
const escapar = texto => texto.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

function nombreModulo(carpeta) {
  const seccion = Number(basename(resolve(carpeta)).match(/^(\d+)-/)?.[1]);
  if (!seccion) return '';
  const temario = leer(join(__dirname, '../TEMARIO.md'));
  const prefijo = '## ' + seccion + '. ';
  const nombre = temario.split('\n').find(linea => linea.startsWith(prefijo))?.slice(prefijo.length).trim();
  if (!nombre) throw new Error('Falta la sección ' + seccion + ' en TEMARIO.md');
  return nombre;
}

function identidad(carpeta) {
  const modulo = nombreModulo(carpeta);
  const curso = leer(join(__dirname, '../README.md')).match(/^# (.+)$/m)[1].trim();
  const titulo = leer(join(carpeta, 'alumno/leccion.md')).match(/^# (.+)$/m)[1].trim();
  const rotulo = modulo ? '<span class="modulo">' + escapar(modulo) + '</span>' : '';
  const cabecera = '<header>' + rotulo + '<span class="clase">' + escapar(titulo) +
    '</span><span class="curso">' + escapar(curso) + '</span></header>';
  const estilos = leer(join(__dirname, 'identidad.css')).trim();
  return { titulo: escapar(titulo), rotulo, cabecera, estilos };
}

async function exportarMiniatura(presentacion) {
  const { chromium } = require('playwright');
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH });
  try {
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, offline: true, reducedMotion: 'reduce' });
    await page.goto(pathToFileURL(presentacion).href);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({
      path: join(dirname(presentacion), 'miniatura.png'),
      style: '#portada .modulo { display: none }'
    });
  } finally {
    await browser.close();
  }
}

module.exports = { nombreModulo, identidad, exportarMiniatura };

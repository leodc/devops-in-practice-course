# Materiales de una clase

El [temario](../README.md) contiene el título y la descripción oficiales. El agente diseña la experiencia de aprendizaje dentro de los [límites del curso](../AGENTS.md). El encargo termina con los materiales locales preparados para su uso. La publicación externa requiere un encargo aparte.

## Localización

Desde la raíz, con Python 3.9 o posterior y sin instalar paquetes, el buscador acepta el título, un fragmento único, la posición en la sección o el número global. Si el texto no aparece en los títulos, también busca en las descripciones.

```sh
python3 scripts/curso.py --lista
python3 scripts/curso.py "opentelemetry"
python3 scripts/curso.py 8.1
python3 scripts/curso.py 08-01
python3 scripts/curso.py 24
```

La bienvenida se encuentra por «presentación del curso», `0` o `00-01`. Las clases van del 1 al 38, sin contar laboratorios. El buscador muestra el título, la descripción, el laboratorio de la sección cuando corresponde, las clases vecinas y la ruta. Si ya existe una carpeta con esa clave, conserva su ubicación. No escribe archivos.

## Uso de los materiales

Cada archivo cumple una función. Su organización interna y la manera de relacionar los materiales quedan abiertas.

| Archivo | Función |
| --- | --- |
| `leccion.md` | Entrada para el estudiante. Empieza con el título oficial como encabezado principal. Permite estudiar sin video y acceder a los recursos. |
| `guion.md` | Voz de Leonel y referencias de realización que permiten grabar la clase, con tiempos estimados. |
| `presentacion.html` | Experiencia visual autocontenida con el mismo título de la lección. |
| `actividad.md` | Práctica que puede intentarse con la información disponible, sin abrir la solución. |
| `solucion.md` | Resolución razonada y medios para comprobar el resultado. |
| `ficha-de-trabajo.pdf` | Recurso de trabajo imprimible en A4, con fondo claro y espacio útil para el estudiante. |
| `miniatura.png` | Composición para video en 16:9, de al menos 1280 × 720, legible en pequeño. |
| `publicacion.md` | Empieza con el título oficial como encabezado principal e incluye la descripción íntegra del temario en un párrafo propio. Los capítulos, recursos y notas de grabación corresponden al desarrollo de la clase. Solo enlaces disponibles y verificados. |

Los ejercicios se pueden abordar con los recursos indicados, incluso cuando la clase se produce fuera de orden. Si hay código, `practica/` contiene lo necesario para ejecutarlo, comprobar el resultado y reiniciar el entorno de forma segura. Los datos y entornos de práctica son aislados, sin secretos ni operaciones reales.

En `produccion/` de la lección se conservan las fuentes y los comandos necesarios para reproducir los derivados, la procedencia de los recursos visuales y las referencias técnicas con fecha y alcance.

## Comprobaciones técnicas

Desde la raíz, `clase` corresponde a la clave y `ruta` a la carpeta indicada por el buscador.

```sh
python3 scripts/curso.py "$clase" --verificar
salida=$(mktemp -d)
node scripts/revisar.cjs "$ruta" "$salida"
pdftoppm -png -r 110 "$ruta/ficha-de-trabajo.pdf" "$salida/ficha"
```

El primer comando comprueba que los títulos de `leccion.md` y `publicacion.md` y la descripción de `publicacion.md` coincidan con el temario. También revisa los archivos, los enlaces Markdown locales y el formato básico del PDF y del PNG.

El revisor visual usa Node, Playwright y Chromium. Identifica cada escena por `.slide` con un `id` propio. Contrasta el título de `leccion.md` con el `h1` de la portada y el `header` de las escenas interiores. Admite cambios tipográficos de mayúsculas y saltos de línea. Recorre la presentación en ambos sentidos, sin red y con movimiento reducido. Guarda capturas a 1920 × 1080, 1280 × 720, 390 × 844 y 768 × 1024. Si las herramientas están instaladas fuera del proyecto, admite `NODE_PATH` y `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH`. También se puede revisar en un navegador y un lector de PDF equivalentes.

La revisión humana cubre la legibilidad del resultado renderizado, la navegación, el movimiento, la portada y la miniatura a 320 × 180, la impresión y cualquier campo rellenable. La práctica y la lectura del guion permiten comprobar la correspondencia entre lo que se dice, lo que se ve y lo que obtiene el estudiante. Las capturas temporales y las dependencias de revisión quedan fuera del repositorio.

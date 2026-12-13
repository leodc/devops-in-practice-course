# Instrucciones para producir el curso

## Interpretar el encargo

Consulta la [descripción del curso](README.md) para conocer el público, el objetivo y la identidad editorial. El [temario](TEMARIO.md) define qué se aprende. El [formato de esta edición](README.md#formato) determina cómo se organiza el contenido y qué da continuidad al curso.

Elige el servicio, el caso, la narrativa, la estrategia didáctica, la práctica, los recursos de apoyo, la duración y el tratamiento visual dentro de ese marco. Delimita el alcance con los temas vecinos y revisa los materiales relacionados que ya existan. Si retomas un caso o hay una dependencia técnica, conserva los hechos y recursos necesarios para darle continuidad.

## Localizar la clase

Busca el tema por clave, concepto, título o fragmento del objetivo. Aplica la [organización de la edición](README.md#organización) para identificar la clase correspondiente. Tanto `2.3` como `02-03` señalan el tercer tema de la segunda área. Para un número global, cuenta las clases desde 1 en orden, sin incluir la bienvenida, los laboratorios ni el proyecto. La bienvenida corresponde a `0` o `00-01`.

Trabaja en `lessons/SS-LL-titulo/`, donde `SS` y `LL` identifican el módulo y la clase. Para el laboratorio usa `SS-lab-titulo/` y para el proyecto, `proyecto-integrador/`. Reutiliza la carpeta de la clave aunque conserve un título anterior. Comprueba que el contenido corresponda al tema antes de actualizarlo. Si quedan varias coincidencias, aclara con el usuario cuál corresponde.

## Preparar los materiales

Dentro de cada unidad, crea dos carpetas, `alumno/` y `maestro/`. Entrega cada unidad por separado y deja la navegación del curso a la plataforma.

Usa el título y el objetivo que correspondan según la organización de la edición. La clave numérica sirve para localizar el tema y queda fuera del título. Para un laboratorio, selecciona objetivos del área, define un resultado comprobable y titúlalo con la práctica técnica que integra esos objetivos.

Conserva el título exacto como encabezado principal de `leccion.md` y `publicacion.md`. Decide cómo enseñar la habilidad y qué evidencia permitirá comprobar que el estudiante la adquirió.

Sustenta los hechos técnicos en fuentes primarias. Distingue los datos ficticios y los supuestos de las mediciones reales. Nunca inventes resultados de comandos o pruebas.

### `alumno/` · Recursos para compartir con el estudiante

Prepara `leccion.md` como lectura autónoma para estudiar o repasar sin reproducir el video. Puede ser el único archivo de esta carpeta. Incluye otros recursos solo cuando ayuden a practicar o comprobar lo aprendido.

- Usa `actividad.md` si el ejercicio necesita instrucciones propias. Si basta una consigna breve, intégrala en la lectura.
- Comparte `solucion.md` por separado cuando comparar el razonamiento después del intento aporte valor. Si el alumno puede comprobar su resultado con criterios o pruebas, inclúyelos en la actividad.
- Usa `practica/` cuando el alumno necesite código, datos u otros archivos. Incluye lo necesario para empezar, comprobar el resultado y reiniciar el ejercicio en un entorno aislado, sin secretos ni operaciones reales.

### `maestro/` · Grabación y publicación

Guarda aquí el material de trabajo del instructor. Si la grabación utiliza un recurso del alumno, enlázalo desde el guion para mantener una sola copia.

- `presentacion.html` es la presentación autocontenida para grabar sin conexión.
- `guion.md` reúne la narración, las indicaciones de grabación, los tiempos estimados y las respuestas que solo necesita el instructor.
- En `publicacion.md`, redacta la descripción para la plataforma con la voz del curso. Explica al estudiante qué podrá hacer y para qué le servirá, dentro del alcance del objetivo. Añade los capítulos y la lista de recursos que se adjuntan a la clase.
- `miniatura.png` es la composición de portada en formato 16:9 de al menos 1280 × 720.
- En `produccion/` conserva las fuentes editables, los recursos exclusivos de la demostración, los comandos de reproducción, la procedencia de los recursos visuales y las referencias técnicas con fecha y alcance.

## Diseñar los recursos visuales

Cada presentación de clase debe de ser visualmente IMPRESIONANTE.

En todos los materiales, prioriza diagramas y representaciones técnicas propias. No uses imágenes de stock ni imites su estética con IA. Genera imágenes con IA solo cuando sean imprescindibles para comprender algo que una representación técnica no comunique con suficiente claridad.

Representa la arquitectura y la comunicación entre servicios con efectos que aclaren las relaciones y la causalidad. Conserva el contexto de medición en las gráficas. Distingue las animaciones ilustrativas de los resultados medidos. Asegura que la información se entienda en pausa, con movimiento reducido y sin depender del color.

Compón para video 16:9 a partir de la [paleta visual](README.md#paleta-visual). Puedes ampliar la paleta según el contexto. Interpreta el título en la portada y en la miniatura con una composición original que invite a reproducir la clase.

Identifica cada escena con la clase CSS `.slide` y un `id` único. Abre con una portada sin `header` y reserva el `h1` para el título oficial. En las escenas interiores, coloca ese título a la izquierda del `header` y el nombre del curso a la derecha.

En las unidades que pertenecen a un módulo, muestra el nombre del módulo sin numeración y con menor jerarquía encima del título, tanto en la portada como en el encabezado interior. Deja el pie libre para el contenido y omite el módulo en la miniatura. Puedes reutilizar la [cabecera compartida](scripts/identidad.cjs) y adaptar su [estilo](scripts/identidad.css) a la composición de la clase.

Habilita flechas y gestos táctiles, sin botones ni instrucciones de navegación. Omite los números de clase y diapositiva y los rótulos como «Test case» o «Caso simulado» en los materiales para el público.

## Verificar y entregar

Contrasta los títulos de los materiales con la fuente vigente para cada unidad, incluso al reutilizar una carpeta. Comprueba que la descripción de publicación refleje el objetivo y que el estudiante pueda realizar la acción prevista y comprobar su resultado. Verifica que `alumno/` contenga solo lo que se va a compartir y que sus instrucciones y enlaces funcionen sin acceso a `maestro/` ni al repositorio.

Desde la raíz, asigna a `ruta` la carpeta de la clase que contiene ambas carpetas. Guarda las capturas y las dependencias de revisión fuera del repositorio.

```sh
salida=$(mktemp -d)
node scripts/revisar.cjs "$ruta" "$salida"
```

Usa el [revisor visual](scripts/revisar.cjs) para recorrer la presentación en ambos sentidos sin conexión y con movimiento reducido. Requiere Node, Playwright y Chromium. Admite `NODE_PATH` y `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` para instalaciones externas. También puedes hacer estas comprobaciones con un navegador equivalente.

Inspecciona las escenas a 1920 × 1080, 1280 × 720, 390 × 844 y 768 × 1024. Revisa el movimiento normal y los gestos. Comprueba la portada y la miniatura a 320 × 180. Contrasta la presentación con el guion. Si hay una práctica, resuélvela con los recursos que recibirá el estudiante.

Entrega enlaces a ambas carpetas, a la lectura y a la presentación. Indica qué comprobaste y qué limitaciones quedan. Publica en la plataforma solo por encargo explícito.

## Mantener la documentación

Mantén la definición y el formato del curso en `README.md`, las áreas, los temas y sus objetivos en `TEMARIO.md` y las instrucciones de trabajo en `AGENTS.md`. Modifica estos archivos solo por petición explícita del usuario. Enlaza cada definición desde donde se usa para evitar duplicarla.

Antes y después de modificar `AGENTS.md` o cualquier criterio general, revisa los tres documentos completos y el revisor visual. Integra el cambio en su sección y resuelve las contradicciones y duplicaciones en su origen. Si necesitas editar un archivo protegido y falta autorización, explica el conflicto y pide permiso para ese cambio.

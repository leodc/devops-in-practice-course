# DevOps desde la práctica

## Identidad del curso y libertad de realización

El [temario](README.md) es la fuente del **título y la descripción oficiales de cada clase**, incluida la bienvenida. Ambos textos forman parte de la propuesta del curso y se conservan íntegros al generar materiales. La descripción expresa lo que el estudiante aprenderá. El guion puede desarrollarlo con palabras propias.

El agente tiene libertad para elegir el servicio, el caso, la narrativa, la forma de enseñar y practicar, el lenguaje visual y el ritmo. Los títulos vecinos y el laboratorio sitúan la clase en el recorrido y ayudan a distinguir qué le corresponde enseñar.

Daniela es el hilo conductor entre aplicaciones independientes. Lo que da sentido al trabajo técnico es su efecto en quien usa el servicio. El vínculo con Daniela puede ser implícito. Ni una situación anterior ni la forma de resolver otra clase condicionan la siguiente. La continuidad importa cuando se retoma deliberadamente un caso o existe una dependencia técnica.

Leonel Castaneda habla de tú en español de América Latina, con la cercanía y la precisión de un colega. La [dirección editorial](produccion/direccion.md) recoge los criterios de calidad que dan identidad al curso.

## Cuando Leonel diga «genera los materiales de la clase …»

El encargo es una lección completa, lista para estudiar y grabar. Usa `python3 scripts/curso.py "título o número"` para obtener el título y la descripción, o consulta el temario directamente. Si hay varias coincidencias, aclara únicamente cuál es la clase. Resuelve las decisiones creativas con autonomía.

En `lessons/SS-LL-titulo-breve/` se reúnen `leccion.md`, `guion.md`, `presentacion.html`, `actividad.md`, `solucion.md`, `ficha-de-trabajo.pdf`, `miniatura.png` y `publicacion.md`. Los recursos ejecutables van en `practica/` cuando correspondan y las fuentes de producción en `produccion/` dentro de la lección. Respeta el alcance de los encargos parciales.

La [guía de producción](produccion/entrega.md) describe la entrega y sus comprobaciones. Revisa los materiales renderizados, prueba la práctica y usa `python3 scripts/curso.py "título o número" --verificar`. Entrega enlaces a la lección y a la presentación e indica qué comprobaste y qué limitaciones quedan.

## Límites de calidad

- **Aprendizaje y rigor.** El estudiante puede aplicar lo aprendido y comprobar su resultado. Los hechos técnicos se sustentan en fuentes primarias. Distingue datos ficticios, supuestos y mediciones reales. Conserva la coherencia entre materiales y nunca inventes resultados.
- **Recursos visuales.** Prioriza diagramas y representaciones técnicas originales en todos los materiales. No uses imágenes de stock ni imites su estética con IA. Genera imágenes con IA solo cuando sean imprescindibles para comprender algo que una representación técnica no comunique con suficiente claridad.
- **Presentación.** Un HTML autocontenido que funciona sin red. La portada muestra el título oficial, sin encabezado, con una composición original que invita a ver la clase incluso en miniatura. Las escenas interiores llevan ese título a la izquierda del encabezado y «DevOps desde la práctica» a la derecha. Usa la paleta base del curso. Los diagramas de arquitectura y comunicación entre servicios incorporan efectos que aclaran las relaciones representadas.
- **Uso y accesibilidad.** Navegación por flechas y gestos táctiles, sin botones ni instrucciones de navegación. Sin números de clase o diapositiva ni rótulos como «Test case» o «Caso simulado». La explicación sigue siendo legible al detenerla y con movimiento reducido.

## Mantenimiento del curso

No modifiques `AGENTS.md` ni `README.md` salvo que el usuario lo pida explícitamente. Generar una clase no implica modificar el temario.

Antes y después de cambiar `AGENTS.md` o cualquier criterio general, revisa conjuntamente las instrucciones, el temario, las guías de producción y las comprobaciones de `scripts/`. Integra el cambio donde corresponde y resuelve las contradicciones y duplicaciones en su origen. Si hace falta modificar un archivo protegido y falta autorización, explica el conflicto y pide permiso para ese cambio.

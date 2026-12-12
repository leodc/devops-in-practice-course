# DevOps desde la práctica

A lo largo del curso acompañamos a Daniela en su día a día. Ella es el hilo conductor entre aplicaciones independientes. Al cambiar de servicio, te sumas al equipo que lo desarrolla y lo opera. Una misma decisión técnica puede tener consecuencias muy diferentes para Daniela según lo que esté intentando hacer.

Aprenderás a llevar cambios desde el código hasta producción y a evaluar su efecto en la experiencia de quien usa el servicio. En los laboratorios podrás experimentar, contrastar resultados y desarrollar tu propio criterio para tomar decisiones de ingeniería.

## Temario

### Bienvenida a DevOps desde la práctica

Soy Leonel Castaneda. Te presentaré a Daniela y te mostraré cómo vamos a aprender DevOps a través de los servicios que usa. Conocerás los requisitos del curso, cómo aprovechar los laboratorios según tu experiencia y qué podrás hacer por tu cuenta en el proyecto final.

### 1. Fundamentos de DevOps y entrega de software

1. **¿Cuándo termina una entrega de software?**

   El despliegue terminó bien. Falta saber si Daniela pudo hacer lo que necesitaba. Conocerás cómo trabajan juntos desarrollo y operaciones en DevOps para acordar qué resultado esperan y cómo comprobarlo en el servicio.

2. **Tu primera operación con una API HTTP**

   Pondrás en marcha una API en tu equipo, crearás un recurso y lo consultarás por su identificador. Aprenderás a comprobar que el servicio conservó los datos que enviaste.

3. **Del commit a la versión que usa Daniela**

   Seguirás un cambio desde Git hasta producción. Relacionarás la revisión del código, el artefacto construido y la versión que atendió una solicitud para comprobar qué cambio llegó al usuario.

4. **Velocidad y estabilidad en las cinco métricas DORA**

   Medirás la frecuencia de despliegue, el tiempo que tarda un cambio en llegar a producción y el tiempo de recuperación tras un despliegue fallido. También calcularás qué proporción de los despliegues provoca fallas y qué proporción se dedica a corregirlas de forma imprevista.

**Laboratorio.** Reconstruir una entrega y localizar dónde se acumulan las demoras a partir del historial de cambios, despliegues e incidentes.

### 2. Diagnóstico con Linux, redes y HTTP

1. **Cuando un servicio no arranca en Linux**

   Localizarás el proceso de la aplicación y revisarás su configuración, sus permisos y sus registros. Aprenderás a distinguir la causa de una falla de arranque de los errores que aparecen después.

2. **El recorrido de una solicitud HTTP**

   Desde la resolución del nombre hasta la respuesta de la aplicación, cada tramo deja pistas distintas. Usarás pruebas de DNS, conectividad, TLS y HTTP para localizar dónde se interrumpe la comunicación.

3. **¿Cuándo es seguro reintentar una operación?**

   Si la respuesta se pierde, la operación puede haberse completado. Aprenderás a consultar su estado y a reconocer qué garantías de idempotencia permiten repetir la solicitud sin duplicar su efecto.

4. **Comprobaciones de salud con Bash**

   Convertirás lo aprendido en una prueba automática que revisa tanto el estado HTTP como el contenido de la respuesta. Usarás el código de salida del script para comunicar el resultado a otras herramientas.

**Laboratorio.** Aislar una falla de acceso y dejar una comprobación automática que confirme la recuperación del servicio.

### 3. Contenedores y entornos reproducibles

1. **Una imagen de Docker que otro equipo pueda ejecutar**

   Identificarás las dependencias de la aplicación y las incorporarás a una imagen que puedas volver a construir. Comprobarás que funciona en un entorno limpio y con un usuario sin privilegios.

2. **Lo que sobrevive al reemplazar un contenedor**

   Con Docker Compose conectarás una API y PostgreSQL en una red privada. Comprobarás qué ocurre con los datos al reemplazar los contenedores y qué papel cumple el volumen.

3. **Una nueva versión con datos de la anterior**

   Separarás la configuración y los secretos de la imagen para usarla en distintos entornos. Al migrar el esquema de la base de datos, comprobarás que la aplicación sigue interpretando correctamente los registros anteriores.

**Laboratorio.** Reproducir un entorno y verificar que una actualización conserva los datos y su significado.

### 4. Integración continua y publicación de versiones

1. **Cambios pequeños que se pueden revisar**

   Dividirás una modificación en partes que un colega pueda evaluar por separado. Decidirás en qué orden integrarlas y configurarás la rama principal para exigir revisión antes de aceptar cambios.

2. **Cómo bloquear una versión con fallas en GitHub Actions**

   Configurarás GitHub Actions para ejecutar pruebas unitarias y de integración antes de publicar una imagen. Reproducirás las dependencias del servicio y comprobarás que una regresión detiene la publicación.

3. **La misma imagen en pruebas y en producción**

   Una etiqueta puede apuntar a contenidos distintos con el tiempo. Usarás el identificador de contenido de la imagen, o digest, para verificar que la versión desplegada es la que superó las pruebas.

**Laboratorio.** Demostrar que una regresión detiene la publicación y rastrear la imagen aprobada hasta el cambio que la originó.

### 5. Seguridad de la cadena de suministro de software

1. **Las dependencias que llegan a producción**

   Crearás un inventario de componentes de software (SBOM) para una imagen. Aprenderás a priorizar los hallazgos según la versión incluida, el uso de la dependencia y su impacto en el servicio.

2. **Firmar imágenes con una identidad temporal**

   Configurarás los permisos del flujo de integración y usarás OpenID Connect (OIDC) para obtener una identidad temporal. Firmarás la imagen y conservarás la evidencia de cómo se construyó.

3. **¿Basta una firma válida para desplegar?**

   Verificarás quién firmó la imagen, de qué repositorio procede y qué proceso la construyó. Contrastarás esa evidencia con una política de confianza para decidir si la versión puede llegar a producción.

**Laboratorio.** Evaluar la procedencia de un artefacto y justificar su aceptación o rechazo antes del despliegue.

### 6. Operación de servicios en Kubernetes

1. **Un servicio con varias réplicas en Kubernetes**

   Crearás un clúster local con kind y desplegarás la aplicación con un Deployment y un Service. Identificarás cómo llega el tráfico a las réplicas y dónde queda el estado que debe sobrevivir a su reemplazo.

2. **Cuándo enviar tráfico y cuándo reiniciar**

   Configurarás las sondas de inicio, disponibilidad y actividad de Kubernetes. Observarás en qué condiciones una réplica deja de recibir solicitudes y cuándo se reinicia un contenedor.

3. **CPU, memoria y reinicios bajo carga**

   Ajustarás las solicitudes y los límites de recursos. Al relacionar el consumo con los eventos del clúster y el estado de los contenedores, podrás explicar por qué una aplicación se vuelve lenta o se reinicia.

**Laboratorio.** Evaluar la disponibilidad del servicio y la persistencia de sus datos durante un despliegue bajo carga.

### 7. Infraestructura como código con OpenTofu

1. **De los requisitos a la infraestructura con OpenTofu**

   Traducirás las necesidades de un servicio a recursos, dependencias y permisos declarados en código. Delimitarás qué administra OpenTofu y qué debe quedar aislado entre entornos.

2. **Qué protege el bloqueo de estado en OpenTofu**

   Cuando dos ejecuciones intentan modificar la misma infraestructura, un plan puede quedar desactualizado. Aprenderás a leer el plan, proteger el estado compartido y reconocer cuándo necesitas volver a calcular los cambios.

3. **Un módulo para distintos entornos**

   Extraerás la configuración común a un módulo reutilizable. Compararás los planes que produce al variar los espacios de nombres y las cuotas para detectar cambios fuera del entorno previsto.

**Laboratorio.** Aprovisionar entornos aislados y reconciliar las diferencias entre los recursos declarados y los que existen.

### 8. Observabilidad y calidad del servicio

1. **De una solicitud a una traza con OpenTelemetry**

   Instrumentarás un servicio para seguir una solicitud a través de sus componentes. Con el identificador de traza podrás reunir los registros relacionados y localizar dónde se consumió el tiempo.

2. **Lo que la latencia no te cuenta**

   Una respuesta rápida puede contener datos que ya perdieron su utilidad. Con Prometheus compararás el tráfico, los errores y la latencia con la antigüedad de la información que recibe Daniela.

3. **Del objetivo de servicio al presupuesto de error**

   Definirás qué cuenta como una operación satisfactoria para quien usa la aplicación. Elegirás un indicador, una ventana de medición y un objetivo de nivel de servicio (SLO) para calcular el margen de fallas y decidir cuándo alertar.

**Laboratorio.** Detectar una degradación que afecta al usuario y comprobar que la alerta refleja el impacto observado.

### 9. GitOps y despliegues graduales

1. **Lo que declara Git y lo que ejecuta el clúster**

   Aplicarás GitOps con Argo CD para mantener el despliegue alineado con la versión declarada. Distinguirás una sincronización completada de una versión disponible para atender solicitudes.

2. **¿Cuánto tráfico recibe la versión canaria?**

   Configurarás un despliegue canario para exponer la versión nueva a una parte del tráfico. Medirás qué proporción recibió realmente cada versión antes de comparar sus resultados.

3. **Ampliar, pausar o revertir un despliegue**

   Usarás los objetivos de servicio para fijar límites de aceptación. Con los resultados de cada versión y el tamaño de las muestras, decidirás si hay evidencia suficiente para avanzar o intervenir.

**Laboratorio.** Tomar una decisión sobre la versión candidata, registrarla en Git y comprobar su efecto en el servicio.

### 10. Respuesta a incidentes y recuperación de datos

1. **El incidente sigue cuando termina tu guardia**

   Reconstruirás la cronología de un incidente y distinguirás los hechos confirmados de las hipótesis. Prepararás un relevo que permita al siguiente equipo continuar la investigación y comunicar el impacto conocido.

2. **RTO y RPO para planificar la recuperación**

   Acordarás cuánto puede durar una interrupción (RTO) y cuántos minutos u horas de datos recientes sería tolerable perder (RPO). Evaluarás si los respaldos y el proceso de recuperación permiten cumplir ambos objetivos.

3. **Después de restaurar PostgreSQL**

   Restaurarás una base de datos en un entorno aislado y verificarás tanto la integridad de los registros como el acceso desde la aplicación. La revisión del incidente te permitirá proponer una mejora y definir cómo evaluar su eficacia.

**Laboratorio.** Medir la recuperación del servicio y de los datos frente a los objetivos acordados y comunicar qué sigue pendiente.

### 11. Ingeniería de plataformas

1. **El primer despliegue de un equipo nuevo**

   Medirás cuánto tarda un equipo en poner en marcha un servicio y dónde necesita ayuda. Separarás el tiempo de trabajo de las esperas para identificar qué conviene mejorar en la plataforma.

2. **Una plataforma que los equipos puedan usar por su cuenta**

   Crearás una plantilla de autoservicio que integre pruebas, despliegue y telemetría. Comprobarás si otro equipo puede utilizarla con la documentación disponible y reconocer quién responde por el servicio.

3. **Revisar un cambio propuesto por IA**

   Evaluarás una modificación de la plataforma a partir de su comportamiento, los permisos que solicita y los controles que conserva. Usarás las pruebas para decidir qué aceptar, qué corregir y qué descartar.

**Laboratorio.** Incorporar un servicio a la plataforma y medir si una mejora reduce la dependencia de otros equipos.

### 12. FinOps y planificación de capacidad

1. **De dónde viene la factura de infraestructura**

   Separarás los cargos de cómputo, almacenamiento y transferencia. Relacionarás cada uno con el uso de los recursos para identificar qué costos cambian al crecer la demanda.

2. **El costo de una operación completada**

   Elegirás una unidad que represente el servicio que realmente recibió el usuario. Calcularás su costo con el gasto y el uso efectivo del mismo período, y expresarás el resultado en moneda local.

3. **¿Cuánta capacidad contratar para el próximo pico de demanda?**

   Compararás configuraciones bajo la misma carga y evaluarás el rendimiento, la calidad del servicio y el costo por unidad. Justificarás cuánta capacidad contratar y en qué condiciones revisarías esa elección.

**Laboratorio.** Seleccionar una configuración que permita cumplir los objetivos de servicio dentro del presupuesto disponible.

## Proyecto integrador · Dos servicios, dos formas de medir el éxito

Te harás cargo de una entrega en dos servicios con necesidades distintas. Usarás lo aprendido para evaluar los despliegues, diagnosticar fallas, comprobar la recuperación y justificar el costo de tus decisiones. El resultado se medirá por lo que Daniela pueda hacer en cada servicio y por la evidencia que tengas para demostrarlo.

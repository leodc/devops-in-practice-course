# Temario de DevOps desde la práctica

## Presentación del curso

1. **Bienvenida a DevOps desde la práctica**

   Comparar los conocimientos previos con los requisitos del curso y decidir cómo aprovechar los laboratorios para preparar el proyecto integrador sobre los servicios que usa Daniela.

## 1. Fundamentos de DevOps y entrega de software

1. **¿Cuándo termina una entrega de software?**

   Definir qué evidencia necesitan desarrollo y operaciones para distinguir un despliegue exitoso de una entrega que permite a Daniela completar su tarea.

2. **Tu primera operación con una API HTTP**

   Iniciar una API HTTP local, crear un recurso y consultarlo por su identificador para verificar que los datos recuperados coinciden con los enviados.

3. **Del commit a la versión que usa Daniela**

   Identificar el commit que originó la versión que atendió una solicitud de Daniela, vinculando el cambio revisado en Git con el artefacto construido y su despliegue.

4. **Velocidad y estabilidad en las cinco métricas DORA**

   Calcular con el historial de entregas e incidentes la frecuencia de despliegue, el tiempo de entrega, el tiempo de recuperación tras un despliegue fallido y las tasas de fallas y de retrabajo.

**Laboratorio.** Reconstruir una entrega y localizar dónde se acumulan las demoras a partir del historial de cambios, despliegues e incidentes.

## 2. Diagnóstico con Linux, redes y HTTP

1. **Cuando un servicio no arranca en Linux**

   Identificar la causa inicial de una falla de arranque en Linux a partir del estado del proceso, su configuración, los permisos y la secuencia de errores en los registros.

2. **El recorrido de una solicitud HTTP**

   Localizar el punto en que se interrumpe una solicitud a partir de los resultados de las pruebas de DNS, conectividad, TLS y HTTP.

3. **¿Cuándo es seguro reintentar una operación?**

   Decidir si conviene consultar el estado de una operación o reintentarla tras perder la respuesta, según las garantías de idempotencia que evitan duplicar su efecto.

4. **Comprobaciones de salud con Bash**

   Escribir un script de Bash que valide tanto el estado HTTP como el contenido de la respuesta y comunique el resultado mediante un código de salida.

**Laboratorio.** Aislar una falla de acceso y dejar una comprobación automática que confirme la recuperación del servicio.

## 3. Contenedores y entornos reproducibles

1. **Una imagen de Docker que otro equipo pueda ejecutar**

   Construir una imagen de Docker reproducible y comprobar que incluye las dependencias necesarias para ejecutar la aplicación en un entorno limpio con un usuario sin privilegios.

2. **Lo que sobrevive al reemplazar un contenedor**

   Conectar una API y PostgreSQL en una red privada con Docker Compose y comprobar qué datos persisten en el volumen al reemplazar los contenedores.

3. **Una nueva versión con datos de la anterior**

   Desplegar una nueva versión con la configuración y los secretos fuera de la imagen y verificar que interpreta correctamente los registros anteriores tras migrar el esquema.

**Laboratorio.** Reproducir un entorno y verificar que una actualización conserva los datos y su significado.

## 4. Integración continua y publicación de versiones

1. **Cambios pequeños que se pueden revisar**

   Dividir un cambio en partes que puedan revisarse por separado, definir su orden de integración y proteger la rama principal para exigir la revisión.

2. **Cómo bloquear una versión con fallas en GitHub Actions**

   Configurar un flujo de GitHub Actions que reproduzca las dependencias del servicio y bloquee la publicación de la imagen si las pruebas unitarias o de integración detectan una regresión.

3. **La misma imagen en pruebas y en producción**

   Verificar mediante el identificador de contenido (*digest*) que la imagen desplegada en producción coincide con la que superó las pruebas, aunque se haya reutilizado la etiqueta.

**Laboratorio.** Demostrar que una regresión detiene la publicación y rastrear la imagen aprobada hasta el cambio que la originó.

## 5. Seguridad de la cadena de suministro de software

1. **Las dependencias que llegan a producción**

   Generar un inventario de componentes de software (SBOM) de una imagen y priorizar los hallazgos según la versión de cada dependencia, su uso y su impacto en el servicio.

2. **Firmar imágenes con una identidad temporal**

   Configurar los permisos del flujo de integración para firmar una imagen con una identidad temporal obtenida mediante OpenID Connect (OIDC) y conservar la evidencia de su construcción.

3. **¿Basta una firma válida para desplegar?**

   Evaluar si la identidad del firmante, el repositorio de origen y el proceso de construcción cumplen la política de confianza exigida para desplegar una imagen.

**Laboratorio.** Evaluar la procedencia de un artefacto y justificar su aceptación o rechazo antes del despliegue.

## 6. Operación de servicios en Kubernetes

1. **Un servicio con varias réplicas en Kubernetes**

   Verificar en un clúster local con `kind` cómo un `Deployment` repone réplicas y un `Service` distribuye el tráfico, e identificar qué estado debe sobrevivir al reemplazo.

2. **Cuándo enviar tráfico y cuándo reiniciar**

   Predecir cuándo Kubernetes retirará una réplica del tráfico o reiniciará un contenedor según la configuración y los resultados de las sondas de inicio, disponibilidad y actividad.

3. **CPU, memoria y reinicios bajo carga**

   Diagnosticar demoras y reinicios bajo carga con los eventos del clúster y el estado de los contenedores, contrastando el consumo de CPU y memoria con las solicitudes y los límites configurados.

**Laboratorio.** Evaluar la disponibilidad del servicio y la persistencia de sus datos durante un despliegue bajo carga.

## 7. Infraestructura como código con OpenTofu

1. **De los requisitos a la infraestructura con OpenTofu**

   Definir en OpenTofu los recursos, dependencias y permisos que requiere un servicio y delimitar qué recursos administra la herramienta y cuáles deben aislarse entre entornos.

2. **Qué protege el bloqueo de estado en OpenTofu**

   Determinar si otra ejecución de OpenTofu dejó un plan desactualizado y explicar qué escrituras simultáneas evita el bloqueo del estado compartido.

3. **Un módulo para distintos entornos**

   Crear un módulo reutilizable de OpenTofu y comparar planes para detectar si un cambio de cuotas o espacios de nombres afecta a otros entornos.

**Laboratorio.** Aprovisionar entornos aislados y reconciliar las diferencias entre los recursos declarados y los que existen.

## 8. Observabilidad y calidad del servicio

1. **De una solicitud a una traza con OpenTelemetry**

   Instrumentar un servicio con OpenTelemetry y usar el identificador de traza para relacionar los registros de una solicitud y localizar en qué componente se acumuló la demora.

2. **Lo que la latencia no te cuenta**

   Detectar en Prometheus cuándo Daniela recibe datos desactualizados pese a una respuesta rápida, contrastando la antigüedad de los datos con la latencia, el tráfico y los errores.

3. **Del objetivo de servicio al presupuesto de error**

   Definir un objetivo de nivel de servicio (SLO) con un indicador de éxito para el usuario y una ventana de medición, calcular el presupuesto de error y decidir cuándo alertar.

**Laboratorio.** Detectar una degradación que afecta al usuario y comprobar que la alerta refleja el impacto observado.

## 9. GitOps y despliegues graduales

1. **Lo que declara Git y lo que ejecuta el clúster**

   Comprobar si Argo CD sincronizó el clúster con la versión declarada en Git y verificar por separado si el servicio ya puede atender solicitudes.

2. **¿Cuánto tráfico recibe la versión canaria?**

   Medir qué proporción de las solicitudes recibió cada versión durante un despliegue canario y compararla con el reparto de tráfico configurado.

3. **Ampliar, pausar o revertir un despliegue**

   Justificar si conviene ampliar el tráfico, pausar o revertir un despliegue según los objetivos de servicio, los resultados de cada versión y el tamaño de las muestras.

**Laboratorio.** Tomar una decisión sobre la versión candidata, registrarla en Git y comprobar su efecto en el servicio.

## 10. Respuesta a incidentes y recuperación de datos

1. **El incidente sigue cuando termina tu guardia**

   Preparar un relevo de guardia con la cronología del incidente, el impacto conocido y las verificaciones pendientes, distinguiendo los hechos confirmados de las hipótesis.

2. **RTO y RPO para planificar la recuperación**

   Evaluar si la estrategia de respaldo y restauración permite cumplir tanto el tiempo máximo de interrupción (RTO) como el límite de pérdida de datos expresado en tiempo (RPO).

3. **Después de restaurar PostgreSQL**

   Restaurar PostgreSQL en un entorno aislado y comprobar la integridad de los registros y el acceso desde la aplicación para proponer una mejora verificable tras el incidente.

**Laboratorio.** Medir la recuperación del servicio y de los datos frente a los objetivos acordados y comunicar qué sigue pendiente.

## 11. Ingeniería de plataformas

1. **El primer despliegue de un equipo nuevo**

   Medir por separado el trabajo activo y las esperas del primer despliegue de un equipo para identificar dónde necesita ayuda y qué parte de la plataforma conviene mejorar.

2. **Una plataforma que los equipos puedan usar por su cuenta**

   Crear una plantilla de autoservicio con pruebas, despliegue y telemetría y comprobar si su documentación permite a otro equipo usarla e identificar al responsable del servicio.

3. **Revisar un cambio propuesto por IA**

   Decidir qué partes de un cambio propuesto por IA aceptar, corregir o descartar según los resultados de las pruebas, los permisos solicitados y los controles que se mantienen.

**Laboratorio.** Incorporar un servicio a la plataforma y medir si una mejora reduce la dependencia de otros equipos.

## 12. FinOps y planificación de capacidad

1. **De dónde viene la factura de infraestructura**

   Relacionar los cargos de cómputo, almacenamiento y transferencia con el consumo de recursos y distinguir los costos fijos de los que varían con la demanda durante el período analizado.

2. **El costo de una operación completada**

   Calcular el costo unitario en moneda local a partir del gasto de un período y la cantidad de operaciones que dieron al usuario el resultado esperado en ese lapso.

3. **¿Cuánta capacidad contratar para el próximo pico de demanda?**

   Justificar cuánta capacidad contratar y cuándo revisar la decisión a partir del rendimiento, la calidad del servicio y el costo unitario de distintas configuraciones bajo la misma carga.

**Laboratorio.** Seleccionar una configuración que permita cumplir los objetivos de servicio dentro del presupuesto disponible.

## Proyecto integrador · Dos servicios, dos formas de medir el éxito

Justificar las decisiones de despliegue y costo de dos servicios con requisitos distintos, diagnosticar fallas y demostrar la recuperación de cada servicio según la operación que Daniela necesita completar.

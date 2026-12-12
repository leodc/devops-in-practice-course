# Temario de DevOps desde la práctica

## Presentación del curso

1. **Bienvenida a DevOps desde la práctica**

   La bienvenida presenta al instructor y el papel de Daniela en el curso. Explica qué conocimientos se dan por adquiridos, cómo aprovechar los laboratorios según la experiencia previa y qué habilidades se evalúan en el proyecto integrador.

## 1. Fundamentos de DevOps y entrega de software

1. **¿Cuándo termina una entrega de software?**

   La clase distingue el éxito de un despliegue del resultado que obtiene Daniela. El foco está en cómo desarrollo y operaciones acuerdan qué significa que el servicio funcione y qué evidencia permite comprobarlo.

2. **Tu primera operación con una API HTTP**

   La clase aborda cómo iniciar una API local, crear un recurso y consultarlo por su identificador para comprobar que el servicio conserva los datos enviados.

3. **Del commit a la versión que usa Daniela**

   La trazabilidad de un cambio abarca el commit en Git, la revisión del código, el artefacto construido y el despliegue. La versión que atendió una solicitud permite determinar qué cambio llegó a Daniela.

4. **Velocidad y estabilidad en las cinco métricas DORA**

   El historial de entregas permite calcular la frecuencia de despliegue, el tiempo que tarda un cambio en llegar a producción y el tiempo de recuperación tras un despliegue fallido. También permite distinguir qué proporción de los despliegues provoca fallas y qué proporción corresponde a correcciones imprevistas.

**Laboratorio.** Reconstruir una entrega y localizar dónde se acumulan las demoras a partir del historial de cambios, despliegues e incidentes.

## 2. Diagnóstico con Linux, redes y HTTP

1. **Cuando un servicio no arranca en Linux**

   El diagnóstico comienza por localizar el proceso y revisar su configuración, permisos y registros. El orden en que aparecen los errores ayuda a distinguir la causa inicial de sus consecuencias.

2. **El recorrido de una solicitud HTTP**

   El recorrido desde la resolución del nombre hasta la respuesta de la aplicación permite localizar una interrupción. La clase aborda qué evidencia aportan las pruebas de DNS, conectividad, TLS y HTTP en cada tramo.

3. **¿Cuándo es seguro reintentar una operación?**

   Una operación puede completarse aunque se pierda la respuesta. La clase examina cuándo consultar su estado y qué garantías de idempotencia permiten repetir la solicitud sin duplicar su efecto.

4. **Comprobaciones de salud con Bash**

   La práctica consiste en escribir un script de Bash que compruebe el estado HTTP y el contenido de la respuesta. El código de salida comunica el resultado a otras herramientas.

**Laboratorio.** Aislar una falla de acceso y dejar una comprobación automática que confirme la recuperación del servicio.

## 3. Contenedores y entornos reproducibles

1. **Una imagen de Docker que otro equipo pueda ejecutar**

   La construcción reproducible de una imagen parte de las dependencias de la aplicación. La ejecución en un entorno limpio y con un usuario sin privilegios permite comprobar si la imagen contiene lo necesario.

2. **Lo que sobrevive al reemplazar un contenedor**

   Una API y PostgreSQL conectados en una red privada con Docker Compose sirven para estudiar el ciclo de vida de los datos. El reemplazo de los contenedores permite distinguir qué persiste en el volumen.

3. **Una nueva versión con datos de la anterior**

   Mantener la configuración y los secretos fuera de la imagen permite reutilizarla entre entornos. Tras migrar el esquema, la aplicación debe seguir interpretando correctamente los registros anteriores.

**Laboratorio.** Reproducir un entorno y verificar que una actualización conserva los datos y su significado.

## 4. Integración continua y publicación de versiones

1. **Cambios pequeños que se pueden revisar**

   La clase aborda cómo dividir una modificación en partes que un colega pueda revisar por separado, decidir en qué orden integrarlas y proteger la rama principal para exigir la revisión.

2. **Cómo bloquear una versión con fallas en GitHub Actions**

   El flujo de GitHub Actions reproduce las dependencias del servicio y ejecuta pruebas unitarias y de integración. La práctica comprueba que una regresión detiene la publicación de la imagen.

3. **La misma imagen en pruebas y en producción**

   Una etiqueta puede apuntar a contenidos distintos a lo largo del tiempo. El identificador de contenido de la imagen, o digest, permite verificar que la versión desplegada coincide con la que superó las pruebas.

**Laboratorio.** Demostrar que una regresión detiene la publicación y rastrear la imagen aprobada hasta el cambio que la originó.

## 5. Seguridad de la cadena de suministro de software

1. **Las dependencias que llegan a producción**

   Un inventario de componentes de software (SBOM) identifica las dependencias de una imagen. La clase cubre cómo elaborar el inventario y priorizar cada hallazgo según la versión incluida, su uso y su impacto en el servicio.

2. **Firmar imágenes con una identidad temporal**

   La práctica abarca la configuración de permisos del flujo de integración, la obtención de una identidad temporal mediante OpenID Connect (OIDC) y la firma de la imagen. El equipo conserva la evidencia de cómo se construyó.

3. **¿Basta una firma válida para desplegar?**

   La evaluación de una imagen frente a una política de confianza abarca la identidad del firmante, el repositorio de origen y el proceso de construcción. El objetivo es justificar si la evidencia disponible permite autorizar el despliegue.

**Laboratorio.** Evaluar la procedencia de un artefacto y justificar su aceptación o rechazo antes del despliegue.

## 6. Operación de servicios en Kubernetes

1. **Un servicio con varias réplicas en Kubernetes**

   En un clúster local creado con kind, la clase explora cómo un Deployment mantiene las réplicas de una aplicación y cómo un Service les dirige tráfico. El análisis incluye dónde se guarda el estado que debe sobrevivir al reemplazo de una réplica.

2. **Cuándo enviar tráfico y cuándo reiniciar**

   Las sondas de inicio, disponibilidad y actividad de Kubernetes intervienen en decisiones diferentes. La clase compara las condiciones que dejan a una réplica fuera del tráfico con las que provocan el reinicio de un contenedor.

3. **CPU, memoria y reinicios bajo carga**

   La relación entre el consumo de recursos, las solicitudes y los límites de CPU y memoria ayuda a explicar el comportamiento de una aplicación bajo carga. Los eventos del clúster y el estado de los contenedores aportan evidencia para investigar demoras y reinicios.

**Laboratorio.** Evaluar la disponibilidad del servicio y la persistencia de sus datos durante un despliegue bajo carga.

## 7. Infraestructura como código con OpenTofu

1. **De los requisitos a la infraestructura con OpenTofu**

   Las necesidades del servicio se traducen en recursos, dependencias y permisos declarados en código. El diseño delimita qué administra OpenTofu y qué recursos deben permanecer aislados entre entornos.

2. **Qué protege el bloqueo de estado en OpenTofu**

   Una ejecución puede dejar desactualizado el plan de otra. La clase aborda la lectura de planes, la protección del estado compartido y las condiciones en que hace falta volver a calcular los cambios.

3. **Un módulo para distintos entornos**

   La configuración común de varios entornos se concentra en un módulo reutilizable. La comparación de planes al variar los espacios de nombres y las cuotas permite detectar cambios fuera del entorno previsto.

**Laboratorio.** Aprovisionar entornos aislados y reconciliar las diferencias entre los recursos declarados y los que existen.

## 8. Observabilidad y calidad del servicio

1. **De una solicitud a una traza con OpenTelemetry**

   La instrumentación de un servicio con OpenTelemetry permite seguir una solicitud a través de sus componentes. El identificador de traza conecta los registros relacionados y ayuda a localizar dónde se consumió el tiempo.

2. **Lo que la latencia no te cuenta**

   Una respuesta rápida puede contener datos que ya perdieron su utilidad. El análisis con Prometheus relaciona el tráfico, los errores y la latencia con la antigüedad de la información que recibe Daniela.

3. **Del objetivo de servicio al presupuesto de error**

   El equipo define qué cuenta como una operación satisfactoria para quien usa el servicio. Con ese criterio elige un indicador, una ventana de medición y un objetivo de nivel de servicio (SLO), calcula el presupuesto de error y decide cuándo alertar.

**Laboratorio.** Detectar una degradación que afecta al usuario y comprobar que la alerta refleja el impacto observado.

## 9. GitOps y despliegues graduales

1. **Lo que declara Git y lo que ejecuta el clúster**

   La reconciliación con Argo CD acerca el estado del clúster a la versión declarada en Git. El análisis de un despliegue con GitOps distingue la sincronización de los recursos de la disponibilidad del servicio para atender solicitudes.

2. **¿Cuánto tráfico recibe la versión canaria?**

   Un despliegue canario dirige parte del tráfico a la versión candidata. La comparación entre el reparto configurado y las solicitudes que recibió cada versión establece la base para interpretar los resultados.

3. **Ampliar, pausar o revertir un despliegue**

   Los objetivos de servicio orientan los límites de aceptación de una versión. La decisión de ampliar el tráfico, pausar o revertir el despliegue depende de los resultados observados y del tamaño de cada muestra.

**Laboratorio.** Tomar una decisión sobre la versión candidata, registrarla en Git y comprobar su efecto en el servicio.

## 10. Respuesta a incidentes y recuperación de datos

1. **El incidente sigue cuando termina tu guardia**

   Una cronología distingue los hechos confirmados de las hipótesis durante un incidente. El relevo comunica el impacto conocido y deja al siguiente equipo en condiciones de continuar la investigación.

2. **RTO y RPO para planificar la recuperación**

   El objetivo de tiempo de recuperación (RTO) expresa cuánto puede durar una interrupción. El objetivo de punto de recuperación (RPO) delimita la pérdida tolerable de datos recientes. Ambos sirven para evaluar los respaldos y el proceso de recuperación.

3. **Después de restaurar PostgreSQL**

   La restauración de una base de datos en un entorno aislado incluye la verificación de la integridad de los registros y del acceso desde la aplicación. La revisión del incidente se concreta en una mejora cuya eficacia se puede comprobar.

**Laboratorio.** Medir la recuperación del servicio y de los datos frente a los objetivos acordados y comunicar qué sigue pendiente.

## 11. Ingeniería de plataformas

1. **El primer despliegue de un equipo nuevo**

   Medir por separado el trabajo activo y las esperas durante el primer despliegue revela qué pasos requieren ayuda de otros equipos y dónde conviene mejorar la plataforma.

2. **Una plataforma que los equipos puedan usar por su cuenta**

   Una plantilla de autoservicio integra pruebas, despliegue y telemetría. Su utilidad se evalúa por la capacidad de otro equipo para usarla con la documentación disponible e identificar quién responde por el servicio.

3. **Revisar un cambio propuesto por IA**

   El análisis de una modificación de la plataforma considera el comportamiento esperado, los permisos solicitados y los controles que conserva. Los resultados de las pruebas sustentan la decisión de aceptar, corregir o descartar cada parte de la propuesta.

**Laboratorio.** Incorporar un servicio a la plataforma y medir si una mejora reduce la dependencia de otros equipos.

## 12. FinOps y planificación de capacidad

1. **De dónde viene la factura de infraestructura**

   El desglose de los cargos de cómputo, almacenamiento y transferencia relaciona cada concepto con el uso de los recursos. El análisis distingue los costos que varían con la demanda de los que permanecen fijos en el período estudiado.

2. **El costo de una operación completada**

   La elección de la unidad de servicio depende de lo que efectivamente recibió el usuario. El cálculo del costo unitario relaciona gasto y uso efectivo durante el mismo período e incluye la conversión del resultado a moneda local.

3. **¿Cuánta capacidad contratar para el próximo pico de demanda?**

   La comparación de configuraciones bajo la misma carga integra rendimiento, calidad del servicio y costo por unidad. Los resultados sustentan la elección de capacidad y las condiciones que justificarían revisarla.

**Laboratorio.** Seleccionar una configuración que permita cumplir los objetivos de servicio dentro del presupuesto disponible.

## Proyecto integrador · Dos servicios, dos formas de medir el éxito

El proyecto reúne la entrega y operación de dos servicios con necesidades diferentes. La evaluación abarca las decisiones de despliegue, el diagnóstico de fallas, la recuperación del servicio y la justificación de los costos. La evidencia de éxito depende de la operación que Daniela necesita completar en cada sistema.

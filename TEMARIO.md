# Temario de DevOps

## 0. Bienvenida

**0.1 DevOps desde la práctica**
Presentación del curso y del maestro, que veremos, como trabajaremos.

## 1. Fundamentos de DevOps y entrega de software

**1.1 Cultura DevOps y responsabilidad compartida**
Definir qué evidencias necesitan desarrollo y operaciones para distinguir el despliegue de un cambio, la activación de una función y el resultado para el usuario.

**1.2 Verificación funcional de una API HTTP**
Crear un recurso, recuperarlo por su identificador y contrastar los códigos de estado HTTP y los datos devueltos con el resultado esperado.

**1.3 Trazabilidad de versiones desde Git hasta producción**
Identificar las versiones que intervinieron en una operación y rastrear cada una hasta su despliegue, artefacto y commit de origen.

**1.4 Métricas DORA de entrega de software**
Calcular por servicio la frecuencia de despliegue, el tiempo del commit a producción, el tiempo de recuperación tras un despliegue fallido y las tasas de fallas y de retrabajo.

**1.5 Flujo de valor y mejora continua**
Localizar cuellos de botella al separar trabajo, espera y retrabajo. Usar la retroalimentación del equipo y los datos de entrega para evaluar una mejora.

## 2. Diagnóstico de fallas en Linux, redes y HTTP

**2.1 Reproducción de fallas y diagnóstico por hipótesis**
Reducir una falla a un caso reproducible, aislar una variable y contrastar explicaciones alternativas con una prueba controlada.

**2.2 Procesos, permisos y registros en Linux**
Diagnosticar una falla de arranque o una terminación inesperada a partir de la configuración, los permisos, el código de salida y los registros del proceso.

**2.3 Diagnóstico de conectividad con DNS, TCP y TLS**
Distinguir fallas de resolución de nombres, conexión al puerto y negociación TLS de una respuesta de error de la aplicación.

**2.4 Tiempos de espera, idempotencia y reintentos HTTP**
Decidir si una operación con resultado incierto puede repetirse sin duplicar efectos y limitar los reintentos para evitar sobrecarga.

**2.5 Automatización de comprobaciones con Bash**
Convertir una prueba manual en un script que valide estado, contenido y tiempo de respuesta y comunique el resultado por su código de salida.

## 3. Contenedores, configuración y persistencia

**3.1 Construcción reproducible de imágenes de contenedor**
Fijar la imagen base y las dependencias, comparar las huellas de dos construcciones independientes con las mismas entradas e investigar las diferencias.

**3.2 Configuración, secretos y privilegios en contenedores**
Ejecutar una imagen sin privilegios innecesarios en distintos entornos, sin incorporar secretos a sus capas ni exponerlos en los registros.

**3.3 Redes, volúmenes y ciclo de vida de los contenedores**
Conectar servicios por nombre y verificar qué datos persisten al reemplazar un contenedor según el almacenamiento utilizado.

**3.4 Migraciones de bases de datos y compatibilidad de esquemas**
Ordenar los cambios de esquema y aplicación para que versiones consecutivas puedan leer y escribir datos durante una actualización.

## 4. Integración y entrega continuas

**4.1 Integración y revisión de cambios en Git**
Dividir cambios en incrementos revisables, proteger la rama principal y evaluar con pruebas las propuestas de código, incluidas las generadas por IA.

**4.2 Integración continua (CI) y pruebas automatizadas**
Configurar una secuencia de construcción y pruebas unitarias, de integración y de regresión que detecte cambios defectuosos antes de publicar una versión.

**4.3 Registro y promoción de artefactos inmutables**
Verificar mediante la huella de contenido (*digest*) que el artefacto promovido a producción coincide con el que superó las pruebas.

**4.4 Entrega continua (CD) y despliegue continuo**
Distinguir la capacidad de desplegar bajo demanda del despliegue automático de cada cambio aprobado y justificar cuándo conviene cada estrategia.

**4.5 Automatización del despliegue y pruebas de humo**
Automatizar la instalación de una versión y comprobar, antes de darla por operativa, que responde y completa una operación crítica.

## 5. Seguridad de la cadena de suministro de software

**5.1 Dependencias, inventario de componentes (SBOM) y vulnerabilidades**
Generar un inventario de dependencias directas y transitivas del artefacto y priorizar correcciones según la exposición y el impacto de cada vulnerabilidad.

**5.2 Identidad y privilegios mínimos en CI/CD**
Restringir los permisos de cada etapa y sustituir credenciales persistentes por acceso temporal mediante federación de identidad con OpenID Connect (OIDC).

**5.3 Firma y procedencia de artefactos**
Firmar un artefacto y comprobar si su huella, el firmante, el origen del código y el proceso de construcción cumplen la política de publicación.

## 6. Infraestructura como código

**6.1 Recursos y planes de infraestructura como código (IaC)**
Declarar recursos y dependencias e identificar en un plan qué se creará, modificará, reemplazará o destruirá.

**6.2 Estado remoto, bloqueo y detección de desvíos (drift)**
Contrastar configuración, estado registrado y recursos reales. Usar el bloqueo para evitar escrituras simultáneas y determinar cuándo recalcular un plan.

**6.3 Módulos reutilizables y aislamiento de entornos**
Parametrizar recursos comunes, aprovisionar entornos aislados y comprobar que un cambio afecta solo al entorno previsto.

## 7. Orquestación de contenedores con Kubernetes

**7.1 Pods, réplicas, Deployments y Services**
Rastrear cómo llega el tráfico a las réplicas de una aplicación y comprobar qué ocurre al reemplazar un Pod.

**7.2 Sondas de Kubernetes (startup, readiness y liveness)**
Configurar las sondas de inicio, disponibilidad y actividad según cuándo conviene esperar, retirar tráfico o reiniciar un contenedor.

**7.3 Solicitudes y límites de CPU y memoria**
Distinguir mediante eventos y métricas un Pod sin nodo disponible, un contenedor con CPU restringida y uno terminado por falta de memoria.

**7.4 Actualizaciones graduales y disponibilidad de réplicas**
Ajustar el ritmo de sustitución de réplicas y verificar cuántas pueden atender tráfico durante una actualización.

## 8. Observabilidad y confiabilidad del servicio

**8.1 Métricas de tráfico, errores, latencia y saturación**
Interpretar tasas y percentiles en ventanas comparables para distinguir un aumento de demanda de una degradación del servicio.

**8.2 Instrumentación, registros y trazas distribuidas**
Propagar el contexto de una solicitud y correlacionar sus trazas, registros y métricas para localizar una demora o una falla.

**8.3 Indicadores de nivel de servicio (SLI)**
Calcular qué proporción de operaciones válidas cumple el criterio de éxito para el usuario según disponibilidad, latencia, exactitud o vigencia de los datos.

**8.4 Objetivos de nivel de servicio (SLO) y presupuesto de error**
Establecer una meta y una ventana de medición, calcular el presupuesto restante y justificar el riesgo de introducir cambios.

**8.5 Alertas de SLO por consumo del presupuesto de error**
Comparar la tasa de consumo en ventanas cortas y largas para distinguir una urgencia operativa de una tendencia que requiere seguimiento.

## 9. GitOps y despliegues progresivos

**9.1 GitOps y reconciliación del estado deseado**
Comprobar cómo un agente obtiene de Git el estado deseado y corrige desvíos de forma continua. Verificar por separado la sincronización y la salud del servicio.

**9.2 Activación selectiva de funciones (feature flags)**
Elegir entre habilitar una función para un grupo de usuarios y dirigir tráfico a otra versión según el alcance y la reversibilidad del cambio.

**9.3 Despliegues canarios y comparación de versiones**
Comparar la versión candidata con la de control usando tráfico observado, muestras suficientes e indicadores de servicio equivalentes.

**9.4 Promoción, pausa y reversión de despliegues (rollback)**
Justificar si conviene ampliar el despliegue, pausarlo, revertirlo o corregir la nueva versión según el impacto observado y la compatibilidad de los datos.

## 10. Respuesta a incidentes y recuperación de datos

**10.1 Severidad, coordinación y comunicación de incidentes**
Clasificar la gravedad según el impacto, asignar responsabilidades y comunicar hechos, incertidumbres y acciones pendientes durante el relevo de guardia.

**10.2 Mitigación y verificación de la recuperación**
Justificar una intervención con datos de impacto y comprobar la recuperación mediante una prueba segura e indicadores comparables con los previos al incidente.

**10.3 Objetivos de tiempo y punto de recuperación (RTO y RPO)**
Traducir la interrupción y la pérdida de datos tolerables en requisitos de respaldo y recuperación.

**10.4 Copias de seguridad y restauración a un punto en el tiempo**
Restaurar datos en un entorno aislado y verificar su integridad y el acceso desde la aplicación. Comparar el tiempo de recuperación y la pérdida de datos del ensayo con los objetivos RTO y RPO.

**10.5 Análisis posterior al incidente (postmortem)**
Reconstruir los hechos sin atribuir culpas, identificar los factores que contribuyeron al incidente y definir acciones preventivas con responsables y criterios de verificación.

## 11. Ingeniería de plataformas

**11.1 Trabajo operativo repetitivo y experiencia de desarrollo**
Medir tiempo de espera, intervención manual y frecuencia de tareas para decidir qué conviene eliminar, simplificar o automatizar.

**11.2 Plataformas internas como producto y autoservicio**
Diseñar una interfaz de autoservicio para una necesidad de los equipos, con valores predeterminados seguros, controles automáticos y gestión de excepciones.

**11.3 Adopción y eficacia de una plataforma interna**
Evaluar la autonomía de los equipos mediante el tiempo al primer despliegue, las solicitudes de ayuda y la tasa de fallas.

## 12. FinOps y planificación de capacidad

**12.1 Asignación de costos y costo por operación exitosa**
Atribuir costos de cómputo, almacenamiento y transferencia a un servicio y dividirlos entre el número de operaciones exitosas del mismo período.

**12.2 Pruebas de carga y límites de capacidad**
Determinar la demanda máxima que cumple los objetivos de servicio e identificar el recurso que se satura primero.

**12.3 Protección ante sobrecarga y degradación controlada**
Evaluar cómo afectan los límites de concurrencia, las colas y el rechazo de solicitudes a las operaciones críticas bajo carga.

**12.4 Previsión de demanda y dimensionamiento de recursos**
Comparar escenarios de capacidad y justificar el margen de reserva o el escalado según la demanda prevista, el costo y los objetivos de servicio.

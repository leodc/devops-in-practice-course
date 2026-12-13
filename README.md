# DevOps desde la práctica

## Identidad del curso

| Aspecto | Definición |
| --- | --- |
| Instructor | Leonel Castaneda |
| Idioma | Español de América Latina |
| Público | Personas con experiencia en desarrollo que empiezan a operar servicios y profesionales de DevOps que quieren profundizar en la toma de decisiones técnicas. |
| Conocimientos de partida | Lectura de código, uso básico de Git y manejo de solicitudes HTTP. |

## Descripción

El curso recorre el ciclo de entrega de software, desde la revisión de un cambio hasta la comprobación de su efecto en producción. Vincula las decisiones de desarrollo y operaciones con la confiabilidad del servicio, la integridad de los datos y el costo de atender la demanda.

## Objetivo

Desarrollar el criterio técnico necesario para entregar y operar software en producción. Al finalizar, el estudiante puede comprobar el efecto de un cambio en quienes usan el servicio, reproducir una falla, justificar una intervención con datos y verificar su resultado.

## Temario

El [temario de DevOps](TEMARIO.md) organiza los conocimientos por áreas y define un objetivo de aprendizaje para cada tema.

## Formato

Esta edición está diseñada para Udemy, en formato de video bajo demanda. Las clases combinan explicación, demostración y práctica en proporciones que dependen del tema. Las lecturas y actividades permiten estudiar sin reproducir el video.

### Hilo conductor

El curso sigue a Daniela, una persona ajena al ámbito de TI, a través de los servicios digitales que usa en su vida cotidiana. Al cambiar de aplicación, el relato se acerca al equipo que desarrolla y opera ese servicio. La continuidad nace de su experiencia, incluso cuando ella queda fuera de escena.

Cada servicio tiene su propia arquitectura, sus datos y sus garantías. Una misma decisión de ingeniería puede tener consecuencias distintas según la operación que Daniela intenta completar. El proyecto final retoma dos de esos servicios para comparar decisiones ante requisitos diferentes.

### Organización

| Componente | Alcance en esta edición |
| --- | --- |
| Bienvenida | **Bienvenida a DevOps desde la práctica** permite contrastar la experiencia previa con los requisitos del curso y decidir cómo aprovechar los laboratorios para preparar el proyecto. |
| Módulos y clases | Cada área del temario corresponde a un módulo. Cada tema se desarrolla en una clase que conserva su título técnico y su objetivo. |
| Laboratorios | Cada módulo cierra con un problema que combina varias habilidades del área en un entorno aislado. El resultado permite comprobar una decisión técnica. |
| Proyecto integrador | **Entrega y recuperación de software en producción** exige justificar decisiones de despliegue y costo, reproducir una falla y demostrar con datos que la intervención recuperó la operación afectada. |

### Entorno de práctica

Las herramientas de referencia incluyen Docker y Compose para entornos locales, PostgreSQL para persistencia, GitHub Actions para automatización, OpenTofu para infraestructura, kind para Kubernetes, OpenTelemetry y Prometheus para observabilidad y Argo CD para GitOps. La selección depende de la habilidad que se quiera demostrar.

## Identidad editorial

**Voz.** El instructor tutea al estudiante y habla con la cercanía y la precisión de un colega. Explica en qué se apoya una decisión y reconoce la incertidumbre cuando falta evidencia.

**Perspectiva.** Las decisiones de ingeniería se explican a partir de sus consecuencias en el servicio. El caso, la narrativa y el ritmo varían según la habilidad que se trabaja.

**Lenguaje visual.** La identidad del curso se apoya en representaciones técnicas originales. El impacto de una composición está en lo que permite descubrir, entender o recordar. La relación entre voz, imagen y movimiento depende del concepto.

### Paleta visual

| Uso | Valores de base |
| --- | --- |
| Fondo y texto | `#101317` y `#f1efe7` |
| Acentos | `#7dd3fc`, `#5eead4` y `#facc15` |
| Superficie y superficie elevada | `#171b20` y `#1f252c` |
| Tonos secundarios y bordes | `#20252b`, `#20262d` y `#333942` |
| Sombra | `0 24px 70px rgb(0 0 0 / 0.36)` |

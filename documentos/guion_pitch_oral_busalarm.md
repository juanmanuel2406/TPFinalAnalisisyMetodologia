# GUIÓN PARA PITCH ORAL - BusAlarm (Próxima Parada)
## Duración total: 15 minutos | Ambos integrantes hablan
## Equipo: Matias Dettez y Juan Manuel Goncalves de Faría

---

# BLOQUE 1: PITCH COMERCIAL (7 minutos)
## Objetivo: Venderle el producto al cliente (profesor Zukowski)

---

### [MATIAS - 3:30 min] — El Problema + La Solución

"Buenos días, profesor Zukowski. Somos Matias Dettez y Juan Manuel Goncalves de Faría, y hoy venimos a presentarles BusAlarm.

**El problema:** Las personas que no se ubican en determinadas zonas no pueden viajar en colectivo sin tener que depender de mirar su ubicación en Google Maps permanentemente. Esto genera estrés, inseguridad, y una experiencia de viaje incómoda. El pasajero no puede relajarse, no puede escuchar música tranquilo, no puede dormirse porque tiene miedo de pasarse la parada.

**La solución:** BusAlarm es una aplicación móvil que elimina ese problema. El usuario abre la app, ve el mapa con todas las paradas disponibles, selecciona su origen y su destino, y activa el seguimiento. Mientras viaja, el sistema detecta automáticamente por qué parada va, calcula la distancia que falta, y cuando está por llegar —específicamente en la parada anterior al destino— activa una alarma sonora y vibratoria. El usuario se prepara y baja sin estrés.

[MOSTRAR MOCKUP/WIREFRAME aquí]
Acá ven la pantalla principal: el mapa con las paradas marcadas. Acá la selección de origen y destino. Y acá el viaje en curso con la información en tiempo real."

---

### [JUAN MANUEL - 3:30 min] — Valor Agregado + Cierre Comercial

"¿Por qué BusAlarm y no simplemente usar Google Maps? Porque Google Maps te muestra el mapa, pero no te avisa cuándo bajarte. Nosotros automatizamos esa parte. El usuario no tiene que mirar el teléfono. El teléfono lo mira a él.

Nuestro valor agregado es claro:
- **Automatización total:** seleccionás destino, iniciás viaje, y el resto lo hace el sistema.
- **Alarma inteligente:** no es una alarma genérica, es una alarma contextual que sabe exactamente cuándo activarse.
- **Simplicidad:** la app está diseñada para que cualquier persona pueda usarla sin tutoriales.

[MOSTRAR PROTOTIPO / WIREFRAMES]
Miren cómo funciona: abrís la app, ves el mapa con todas las paradas. Tocás tu origen, tocás tu destino, y presionás 'Iniciar viaje'. El sistema hace el resto. Cuando estés por llegar, el teléfono suena y vibra. Bajás tranquilo.

Invertir en BusAlarm es apostar por una solución real para un problema que afecta a millones de personas todos los días. Es simple, es efectivo, y es necesario."

---

# BLOQUE 2: DEFENSA DEL BACKEND TÉCNICO (7 minutos)
## Objetivo: Demostrar conocimiento de la materia ante el Auditor Técnico

---

### [MATIAS - 2:30 min] — ¿Por qué metodología ágil vs tradicional?

"Para BusAlarm elegimos **Scrum**, un marco de trabajo ágil. Las razones:

1. **Requisitos evolutivos.** Sabemos las 15 funciones base, pero en una app de este tipo los requisitos pueden cambiar cuando empecemos a probar con datos reales. Con la metodología tradicional en cascada, cambiar algo a mitad de camino implica romper todo el plan. Con Scrum, simplemente ajustamos el backlog.

2. **Validación temprana.** Necesitamos probar rápido si el GPS funciona bien, si la detección de paradas es precisa, si la alarma se activa correctamente. Los Sprints de 2 semanas nos permiten iterar rápido.

3. **Riesgo controlado.** Las funciones de detección de parada actual (HU-10), detección de parada anterior al destino (HU-12) y la alarma (HU-13) tienen riesgo técnico. En Scrum priorizamos los riesgos más grandes primero para validarlos temprano.

La metodología tradicional sería útil si el producto estuviera 100% definido y no hubiera incertidumbre técnica, pero en una app móvil con GPS hay mucha incertidumbre. Ágil es el camino correcto."

---

### [JUAN MANUEL - 2:30 min] — El debate más intenso del Planning

"El debate más intenso fue en el Sprint Planning del Sprint 1. Teníamos que decidir si arrancar con el módulo de autenticación (inicio de sesión y registro) o directamente con el mapa y la detección GPS.

**Propuesta A (Matias):** Empezar con login y registro. Es lo seguro, lo predecible, y nos permite tener la base del sistema funcionando rápido.

**Propuesta B (Juan Manuel):** Arrancar con el mapa y el GPS. Es el corazón del producto. Si no logramos que funcione bien, el proyecto no tiene sentido.

¿Cómo lo resolvimos? Aplicando el **principio de gestión de riesgos de Scrum**: identificar el riesgo más grande y tacklearlo primero. La geolocalización y detección de paradas cercanas (HU-03 y HU-04) tienen un riesgo técnico considerable por las restricciones de GPS en iOS y Android. Decidimos incluirlas en el Sprint 1 junto con autenticación, dedicando los primeros días a un spike técnico para probar el comportamiento del GPS en ambos sistemas operativos.

Resultado: aprendimos que en iOS necesitamos el permiso 'always' y que en Android debemos manejar correctamente el Doze Mode. Ese conocimiento nos permitió estimar con precisión el esfuerzo real del proyecto."

---

### [MATIAS - 1 min] — Gestión del cambio

"Escenario: a mitad del proyecto, el cliente pide 'Quiero que BusAlarm también tenga un navegador paso a paso con indicaciones peatonales después de bajar del colectivo'.

Esto implica nuevas HU. En cascada sería una catástrofe. En Scrum:

1. El cambio va al Product Backlog.
2. Lo estimamos con Fibonacci.
3. Decidimos: ¿sacamos funciones de baja prioridad? ¿Agregamos un Sprint?

El cambio no es un problema, es una variable más del plan. El cliente decide qué prioriza."

---

### [JUAN MANUEL - 1 min] — Cierre y métricas

"Para cerrar, las métricas del proyecto:

| Métrica | Valor |
|---------|-------|
| Requerimientos funcionales | 15 (RF01 a RF15) |
| Requerimientos no funcionales | 5 (RNF01 a RNF05) |
| Historias de Usuario | 15 (HU-01 a HU-15) + 5 extras |
| Puntos de Historia totales | ~60 puntos |
| Horas estimadas totales | 80 horas |
| Sprints planificados | 3 desarrollo + 1 estabilización |
| Equipo | Matias Dettez y Juan Manuel Goncalves |

Demostramos análisis de requisitos, justificación metodológica, plan de proyecto con Fibonacci, y un producto que resuelve un problema real.

**BusAlarm: viajá tranquilo, nosotros te avisamos. Gracias."**

---

# RECOMENDACIONES PARA LA PRESENTACIÓN VISUAL

| Diapositiva | Contenido |
|-------------|-----------|
| 1 | Portada: BusAlarm + integrantes + profesor |
| 2 | El Problema (persona perdida mirando el celular) |
| 3 | La Solución (flujo: mapa → seleccionar → viajar → alarma) |
| 4 | Prototipo / Mockups (capturas de pantalla) |
| 5 | Comparativa vs Google Maps (tabla simple) |
| 6 | ¿Por qué Ágil? (vs Tradicional) |
| 7 | Product Backlog (tabla resumen) |
| 8 | Gestión del Cambio (diagrama simple) |
| 9 | Métricas del Proyecto |
| 10 | Cierre: "Viajá tranquilo, nosotros te avisamos" |

**Regla visual:** Muchas imágenes, poco texto. Las diapositivas son apoyo visual, no un guión.

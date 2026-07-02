# CONTENIDO PARA NOTION - BusAlarm (Próxima Parada)

Copia y pega esto en la IA de Notion para que genere la base de datos relacional.

---

## INSTRUCCIONES PARA LA IA DE NOTION

> "Creá una base de datos relacional en Notion llamada 'BusAlarm - Product Backlog' con las propiedades: Nombre (título), Historia de Usuario (texto), Prioridad (select: Alta/Media/Baja), Puntos de Historia (número), Justificación de Riesgo (texto), Sprint Asignado (select: Sprint 1/Sprint 2/Sprint 3/Sprint 4), Estado (select: Por Hacer/En Proceso/Terminado), Criterios de Aceptación (texto). Luego creame las siguientes 15 Historias de Usuario con todos los datos completos:"

---

## HISTORIAS DE USUARIO (PRODUCT BACKLOG)

### HU-01: Inicio de sesión
- **Historia:** Como usuario, quiero iniciar sesión con mi usuario y contraseña, para acceder a mi cuenta y cargar mis configuraciones guardadas.
- **Prioridad:** Alta
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Funcionalidad estándar de autenticación. Riesgo bajo. Depende de un backend seguro.
- **Sprint:** Sprint 1
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El formulario valida que los campos no estén vacíos.
  - Verifica usuario y contraseña contra el backend.
  - Si las credenciales son incorrectas, muestra un mensaje de error.
  - Al iniciar sesión correctamente, carga las configuraciones guardadas del usuario.

### HU-02: Registro de usuario
- **Historia:** Como usuario nuevo, quiero registrarme proporcionando mi nombre, email y contraseña, para crear una cuenta en el sistema.
- **Prioridad:** Alta
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Funcionalidad CRUD estándar. Riesgo bajo.
- **Sprint:** Sprint 1
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El formulario solicita nombre, email y contraseña.
  - Valida que el email tenga formato correcto.
  - Valida que la contraseña tenga al menos 6 caracteres.
  - Guarda los datos del usuario de forma segura en la base de datos.

### HU-03: Visualización del mapa de paradas
- **Historia:** Como usuario, quiero ver un mapa interactivo con todas las paradas de colectivo disponibles, para ubicarme visualmente en la ciudad.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Integración con API de mapas (Google Maps/OSM). Riesgo medio por licencias y límites de requests.
- **Sprint:** Sprint 1
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El mapa se carga mostrando calles y ubicaciones.
  - Todas las paradas aparecen dibujadas como marcadores en el mapa.
  - El mapa permite hacer zoom y desplazarse.
  - El mapa se centra en la ubicación del usuario al cargar.

### HU-04: Detección de paradas cercanas
- **Historia:** Como usuario, quiero que el sistema detecte mi ubicación actual y me muestre las paradas más próximas, para saber dónde puedo tomar el colectivo.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Requiere acceso a GPS del dispositivo. Riesgo medio por restricciones de permisos en iOS y Android.
- **Sprint:** Sprint 1
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Obtiene la ubicación GPS actual del usuario.
  - Busca y lista las paradas más cercanas (radio de 500 m).
  - Muestra las paradas cercanas destacadas en el mapa.
  - Actualiza la lista si el usuario se mueve.

### HU-05: Búsqueda de parada por nombre
- **Historia:** Como usuario, quiero buscar una parada específica escribiendo su nombre, para encontrarla rápidamente sin tener que navegar el mapa.
- **Prioridad:** Media
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Búsqueda en base de datos. Riesgo bajo.
- **Sprint:** Sprint 1
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El campo de búsqueda muestra sugerencias mientras el usuario escribe.
  - Busca coincidencias parciales en los nombres de las paradas.
  - Los resultados se muestran en una lista y en el mapa.
  - Si no hay coincidencias, muestra un mensaje indicándolo.

### HU-06: Selección de parada de origen
- **Historia:** Como usuario, quiero seleccionar la parada donde voy a subirme al colectivo, para que el sistema sepa dónde comienza mi viaje.
- **Prioridad:** Alta
- **Puntos de Historia:** 2
- **Justificación de Riesgo:** Interacción de usuario simple. Riesgo bajo.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El usuario puede tocar una parada en el mapa para seleccionarla como origen.
  - La parada seleccionada se marca visualmente en el mapa (ej: color verde).
  - El usuario puede cambiar la selección si se equivoca.
  - Se guarda la parada de origen para usarla en el cálculo de ruta.

### HU-07: Selección de parada de destino
- **Historia:** Como usuario, quiero seleccionar la parada donde voy a bajarme, para que el sistema calcule la ruta y me alerte cuando esté por llegar.
- **Prioridad:** Alta
- **Puntos de Historia:** 2
- **Justificación de Riesgo:** Similar a HU-06. Riesgo bajo.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El usuario puede tocar una parada en el mapa para seleccionarla como destino.
  - La parada seleccionada se marca visualmente en el mapa (ej: color rojo).
  - Se valida que el destino sea diferente al origen.
  - Se guarda la parada de destino para el seguimiento.

### HU-08: Cálculo de cantidad de paradas
- **Historia:** Como usuario, quiero saber cuántas paradas hay entre mi origen y mi destino, para tener una idea de la duración del viaje.
- **Prioridad:** Media
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Algoritmo de conteo sobre la secuencia de paradas. Riesgo bajo.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Cuenta las paradas intermedias entre origen y destino.
  - Muestra el resultado visiblemente en la pantalla.
  - Actualiza el cálculo si el usuario cambia origen o destino.
  - El cálculo considera el sentido del recorrido.

### HU-09: Inicio de seguimiento del viaje
- **Historia:** Como usuario, quiero iniciar el seguimiento cuando subo al colectivo, para que el sistema comience a monitorear mi ubicación.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Activa GPS en modo continuo. Riesgo medio por consumo de batería.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - El usuario presiona un botón "Iniciar viaje" para comenzar.
  - El sistema activa el GPS y comienza a verificar la ubicación.
  - Se muestra un indicador visual de que el seguimiento está activo.
  - El sistema continúa funcionando aunque la app pase a segundo plano.

### HU-10: Detección de parada actual
- **Historia:** Como usuario, quiero que el sistema detecte automáticamente cerca de qué parada me encuentro durante el viaje, para saber mi progreso.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Comparación constante de coordenadas GPS contra base de datos. Riesgo medio por precisión del GPS.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Compara las coordenadas GPS actuales con las coordenadas de cada parada.
  - Identifica la parada más cercana al usuario.
  - Actualiza la parada actual automáticamente al pasar cada nueva parada.
  - Muestra el nombre de la parada actual en pantalla.

### HU-11: Cálculo de distancia al destino
- **Historia:** Como usuario, quiero saber en todo momento cuánta distancia me falta para llegar a mi destino, para saber cuánto falta.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Algoritmo de cálculo de distancia geográfica. Riesgo medio por precisión y actualización constante.
- **Sprint:** Sprint 2
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Calcula la distancia entre la posición actual y la parada de destino.
  - Muestra la distancia en metros o kilómetros.
  - Se actualiza constantemente a medida que el usuario avanza.
  - El margen de error es inferior al 5%.

### HU-12: Detección de parada anterior al destino
- **Historia:** Como usuario, quiero que el sistema detecte cuando estoy en la parada anterior a mi destino, para prepararme para bajar.
- **Prioridad:** Alta
- **Puntos de Historia:** 8
- **Justificación de Riesgo:** Lógica de navegación por secuencia de ruta. Riesgo medio-alto por necesidad de datos precisos de recorrido.
- **Sprint:** Sprint 3
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Compara la parada actual detectada con la secuencia de la ruta.
  - Verifica si la parada actual es la inmediatamente anterior al destino.
  - Cuando se cumple la condición, activa el disparador para la alarma.
  - Funciona correctamente incluso si el GPS tiene cierta imprecisión.

### HU-13: Activación de alarma de descenso
- **Historia:** Como usuario, quiero que el sistema active una alarma sonora y vibratoria cuando esté por llegar a mi destino, para saber que debo bajarme.
- **Prioridad:** Alta
- **Puntos de Historia:** 5
- **Justificación de Riesgo:** Integración con sistema de notificaciones del SO. Riesgo medio por diferencias entre iOS y Android.
- **Sprint:** Sprint 3
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Reproduce un sonido de alerta claramente audible.
  - Activa la vibración del teléfono.
  - Muestra una notificación en pantalla indicando "Preparate para bajar".
  - La alarma se mantiene activa hasta que el usuario la confirma.

### HU-14: Visualización de información del viaje
- **Historia:** Como usuario, quiero ver durante el viaje información como la parada actual, la próxima parada y la distancia restante, para estar informado.
- **Prioridad:** Media
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Visualización de datos ya calculados. Riesgo bajo.
- **Sprint:** Sprint 3
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Muestra el nombre de la parada actual en tiempo real.
  - Muestra el nombre de la próxima parada.
  - Muestra la distancia restante al destino.
  - La información se actualiza automáticamente.

### HU-15: Finalización del viaje
- **Historia:** Como usuario, quiero que el sistema finalice el seguimiento automáticamente al llegar a mi destino, para no consumir batería innecesariamente.
- **Prioridad:** Alta
- **Puntos de Historia:** 3
- **Justificación de Riesgo:** Detección de llegada y limpieza de recursos. Riesgo bajo.
- **Sprint:** Sprint 3
- **Estado:** Por Hacer
- **Criterios de Aceptación:**
  - Detecta cuando el usuario llega a la parada de destino.
  - Desactiva el GPS automáticamente.
  - Guarda el registro del recorrido realizado en el historial.
  - Muestra un resumen del viaje (origen, destino, tiempo).

---

## FUNCIONES EXTRAS (OPCIONALES - Sprint 4)

### HU-16: Guardar destinos favoritos
- **Historia:** Como usuario, quiero guardar recorridos frecuentes como favoritos, para no tener que configurarlos cada vez.
- **Prioridad:** Baja
- **Puntos de Historia:** 2
- **Sprint:** Sprint 4

### HU-17: Historial de viajes
- **Historia:** Como usuario, quiero consultar mis viajes anteriores con fecha, origen y destino, para tener un registro de mis trayectos.
- **Prioridad:** Baja
- **Puntos de Historia:** 3
- **Sprint:** Sprint 4

### HU-18: Compartir ubicación
- **Historia:** Como usuario, quiero compartir mi ubicación actual con un contacto de confianza, para que sepan dónde estoy durante el viaje.
- **Prioridad:** Baja
- **Puntos de Historia:** 3
- **Sprint:** Sprint 4

### HU-19: Modo accesibilidad
- **Historia:** Como usuario con dificultades visuales, quiero alertas más fuertes y una interfaz de alto contraste, para poder usar la app sin problemas.
- **Prioridad:** Baja
- **Puntos de Historia:** 3
- **Sprint:** Sprint 4

### HU-20: Funcionamiento sin conexión
- **Historia:** Como usuario, quiero poder descargar mapas y datos de paradas previamente, para usar la app incluso sin conexión a internet.
- **Prioridad:** Baja
- **Puntos de Historia:** 8
- **Sprint:** Sprint 4

---

## SPRINT BACKLOG - SPRINT 1 (Primer Sprint de Desarrollo)

**Capacidad del equipo:** 2 integrantes × 8 horas/semana × 2 semanas = 32 horas
**Puntos de Historia máximos:** ~13 puntos (asumiendo ~2.5 horas por punto)

### Tareas del Sprint 1:

| Tarea | HU Relacionada | Estado | Responsable |
|-------|---------------|--------|-------------|
| Configurar proyecto base | - | En Proceso | Matias / Juan Manuel |
| Crear pantalla de inicio de sesión | HU-01 | Por Hacer | - |
| Crear formulario de registro | HU-02 | Por Hacer | - |
| Configurar backend de autenticación | HU-01, HU-02 | En Proceso | - |
| Integrar API de mapas (Google Maps) | HU-03 | Por Hacer | - |
| Cargar marcadores de paradas en el mapa | HU-03 | Por Hacer | - |
| Implementar detección de GPS | HU-04 | Por Hacer | - |
| Mostrar paradas cercanas en mapa | HU-04 | Por Hacer | - |
| Implementar buscador de paradas | HU-05 | Por Hacer | - |

---

## VISTA KANBAN

### Por Hacer
- HU-03: Mapa con paradas
- HU-04: GPS y paradas cercanas
- HU-05: Buscador de paradas

### En Proceso
- HU-01: Inicio de sesión
- HU-02: Registro
- Configuración proyecto base

### Terminado
- (A completar durante el Sprint)

---

## ESTRUCTURA DE LA BASE DE DATOS RELACIONAL EN NOTION

Para que la IA de Notion lo entienda, pedile:

> "Creá las siguientes bases de datos relacionadas:
>
> 1. **Product Backlog** (tabla maestra) con propiedades: Nombre, Historia de Usuario, Prioridad, Puntos de Historia, Justificación de Riesgo, Sprint (relación con Sprints), Estado, Criterios de Aceptación
>
> 2. **Sprints** con propiedades: Nombre, Fecha Inicio, Fecha Fin, Capacidad (horas), Objetivo
>
> 3. **Equipo** con propiedades: Nombre, Rol, Email
>
> 4. Creá una vista Kanban filtrada por Sprint Actual que muestre Estado (Por Hacer / En Proceso / Terminado)
>
> 5. Vinculá las bases de datos con relaciones: Product Backlog → Sprints, Product Backlog → Equipo"

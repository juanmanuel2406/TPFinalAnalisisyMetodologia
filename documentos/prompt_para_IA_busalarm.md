# 🚌 BusAlarm — Próxima Parada
## Prompt completo para que una IA genere la app con Firebase

---

## 1. CONTEXTO DEL PROYECTO

**Nombre:** BusAlarm (o "Próxima Parada")
**Materia:** Análisis y Metodologías de Sistemas — TP Final
**Estudiantes:** Matias Dettez y Juan Manuel Goncalves de Faría
**Profesor:** Jonathan Zukowski
**Fecha:** Julio 2026

**Idea central:** Aplicación móvil (web Progresive Web App) de movilidad urbana asistida por GPS que resuelve el problema de la desorientación y el olvido de los pasajeros al viajar en transporte público. El usuario selecciona la línea de colectivo y la parada de destino; mediante geolocalización en tiempo real, calcula la distancia al objetivo y activa una alarma sonora y vibratoria minutos antes de llegar.

---

## 2. TECH STACK

- **Frontend:** HTML + CSS + JavaScript vanilla (Single Page Application)
- **Mapa:** Leaflet.js (gratuito, sin API key)
- **Base de datos:** Firebase Firestore (tiempo real)
- **Autenticación:** Firebase Auth (email/contraseña + Google)
- **Hosting:** Firebase Hosting o Vercel
- **GPS:** Geolocation API del navegador
- **Alarma:** Web Audio API + Vibration API + Notifications API
- **Persistencia local:** localStorage para sesión y offline parcial

---

## 3. ESTRUCTURA DE FIREBASE (FIRESTORE)

### Colección: `users`
```
- id (string): UID de Firebase Auth
- name (string)
- email (string)
- createdAt (timestamp)
- prefs (map):
    - alarmRadius (number): 200 | 500 | 1000 (metros)
    - vibration (boolean)
    - sound (boolean)
```

### Colección: `lines`
```
- id (string): ej "60", "152"
- name (string): ej "Línea 60"
- company (string): ej "DOTA"
- color (string): ej "#e53935"
- stops (array de maps):
    - id (string): ej "60_01"
    - name (string): ej "Av. Cabildo y Juramento"
    - lat (number)
    - lng (number)
```

### Colección: `history`
```
- id (string): auto-generado
- userId (string): referencia a users
- lineId (string)
- lineName (string)
- originName (string)
- destName (string)
- stopCount (number)
- distance (number): en metros
- timestamp (timestamp)
```

### Colección: `favorites`
```
- id (string): auto-generado
- userId (string)
- name (string): ej "Ir al Trabajo"
- lineId (string)
- destId (string)
```

---

## 4. FUNCIONALIDADES (15 RF)

1. **Inicio de sesión** — Firebase Auth con email/contraseña
2. **Registro de usuario** — Crear cuenta con nombre, email, contraseña
3. **Mapa interactivo** — Leaflet con todas las paradas georreferenciadas
4. **Paradas cercanas** — Detectar GPS y mostrar las más próximas
5. **Búsqueda de parada** — Buscador por nombre con autocompletado
6. **Seleccionar origen** — Tocar en el mapa o lista para elegir subida
7. **Seleccionar destino** — Tocar en el mapa o lista para elegir bajada
8. **Contar paradas** — Calcular paradas entre origen y destino
9. **Iniciar seguimiento** — Botón que activa GPS + Firebase listener
10. **Detectar parada actual** — Comparar GPS con coordenadas de paradas en tiempo real
11. **Calcular distancia al destino** — Haversine en tiempo real
12. **Detectar parada anterior al destino** — Cuando el usuario está a 1 parada de llegar
13. **Activar alarma** — Sonido + vibración + notificación al llegar
14. **Info del viaje** — Parada actual, próxima parada, distancia restante
15. **Finalizar viaje** — Detener GPS, guardar en historial

### Extras:
16. Destinos favoritos
17. Historial de viajes (Firestore)
18. Compartir ubicación (Web Share API)
19. Modo accesibilidad (alto contraste, alertas más fuertes)
20. Funcionamiento sin conexión (Service Worker + cache de líneas)

---

## 5. DISEÑO VISUAL

- **Colores:** Fondo oscuro #0a1628, naranja acento #ff8c00, blanco para paneles
- **Estilo:** Mobile-first, cabecera oscura degradada, panel inferior blanco con bordes redondeados (16px), sombras suaves
- **Mapa:** Ocupa toda la pantalla, controles de zoom abajo a la derecha
- **Panel inferior:** Colapsable, con handle arrastrable, chips de líneas en scroll horizontal, lista de paradas con scroll
- **Touch targets:** Mínimo 44px altura, ideal 48px
- **Safe areas:** Respetar notchs con env(safe-area-inset)
- **Íconos:** Emojis (no usar librerías de íconos)
- **Tipografía:** -apple-system, Segoe UI, sans-serif
- **Toast:** Notificaciones flotantes arriba del centro

---

## 6. FLUJO DE LA APP

### Auth Screen
```
Login: email + contraseña → Firebase Auth
Register: nombre + email + contraseña → Firebase Auth + crear doc en users
```

### Home Screen
```
1. Cargar mapa centrado en ubicación actual
2. Mostrar todas las paradas como círculos en el mapa
3. Buscador con autocompletado
4. Panel inferior: chips de líneas (scroll horizontal)
5. Al seleccionar línea: mostrar solo sus paradas en mapa y lista
6. Tap en parada → seleccionar origen (verde)
7. Tap en otra → seleccionar destino (rojo)
8. Dibujar ruta con polyline naranja
9. Mostrar resumen: cantidad de paradas, distancia
10. Botón "Iniciar viaje"
```

### Tracking Screen
```
1. GPS watchPosition cada 3 segundos
2. Calcular parada más cercana (Haversine)
3. Mostrar en panel: parada actual, distancia al destino, paradas restantes
4. Lista de paradas del recorrido con marcador de progreso
5. Cuando parada actual = parada anterior al destino O distancia < 150m:
   → Activar alarma (sonido + vibración + notificación)
6. Botón "Llegué" → detener GPS, guardar en historial
```

---

## 7. BASE DE DATOS INICIAL (7 líneas, ~70 paradas)

```javascript
const LINEAS = [
  { id:'60', name:'Línea 60', company:'DOTA', color:'#e53935', stops:[
    { id:'60_01', name:'Av. Cabildo y Juramento', lat:-34.5591, lng:-58.4582 },
    { id:'60_02', name:'Av. Cabildo y Monroe', lat:-34.5535, lng:-58.4578 },
    { id:'60_03', name:'Av. Cabildo y Olazábal', lat:-34.5480, lng:-58.4572 },
    { id:'60_04', name:'Av. Cabildo y Congreso', lat:-34.5425, lng:-58.4566 },
    { id:'60_05', name:'Av. Cabildo y La Pampa', lat:-34.5370, lng:-58.4560 },
    { id:'60_06', name:'Av. Cabildo y Ruiz Huidobro', lat:-34.5315, lng:-58.4554 },
    { id:'60_07', name:'Estación Belgrano C', lat:-34.5588, lng:-58.4495 },
    { id:'60_08', name:'Av. Crámer y Mendoza', lat:-34.5532, lng:-58.4490 },
    { id:'60_09', name:'Av. Crámer y Blanco Encalada', lat:-34.5476, lng:-58.4485 },
    { id:'60_10', name:'Av. Crámer y Olazábal', lat:-34.5422, lng:-58.4479 },
    { id:'60_11', name:'Av. del Libertador y Juramento', lat:-34.5572, lng:-58.4420 },
    { id:'60_12', name:'Av. del Libertador y Monroe', lat:-34.5518, lng:-58.4415 },
    { id:'60_13', name:'Av. del Libertador y Olazábal', lat:-34.5464, lng:-58.4410 },
    { id:'60_14', name:'Av. del Libertador y Congreso', lat:-34.5410, lng:-58.4405 },
    { id:'60_15', name:'Av. del Libertador y La Pampa', lat:-34.5355, lng:-58.4399 },
  ]},
  { id:'152', name:'Línea 152', company:'Micro Omnibus Norte', color:'#1e88e5', stops:[
    { id:'152_01', name:'Facultad de Derecho', lat:-34.5825, lng:-58.3925 },
    { id:'152_02', name:'Av. Santa Fe y Pueyrredón', lat:-34.5870, lng:-58.3990 },
    { id:'152_03', name:'Av. Santa Fe y Callao', lat:-34.5895, lng:-58.4060 },
    { id:'152_04', name:'Av. Santa Fe y Cerrito', lat:-34.5910, lng:-58.4120 },
    { id:'152_05', name:'Av. Santa Fe y 9 de Julio', lat:-34.5930, lng:-58.4180 },
    { id:'152_06', name:'Av. Santa Fe y Bouchard', lat:-34.5945, lng:-58.4240 },
    { id:'152_07', name:'Av. Corrientes y Callao', lat:-34.5980, lng:-58.4050 },
    { id:'152_08', name:'Av. Corrientes y Maipú', lat:-34.5995, lng:-58.4120 },
    { id:'152_09', name:'Av. Corrientes y Florida', lat:-34.6005, lng:-58.4180 },
    { id:'152_10', name:'Av. Corrientes y Alem', lat:-34.6015, lng:-58.4240 },
    { id:'152_11', name:'Av. de Mayo y 9 de Julio', lat:-34.6035, lng:-58.4160 },
    { id:'152_12', name:'Plaza de Mayo', lat:-34.6050, lng:-58.4200 },
  ]},
  { id:'29', name:'Línea 29', company:'Expreso Quilmes', color:'#43a047', stops:[
    { id:'29_01', name:'Estación Retiro', lat:-34.5910, lng:-58.3750 },
    { id:'29_02', name:'Av. Paseo Colón y Belgrano', lat:-34.6115, lng:-58.3800 },
    { id:'29_03', name:'Av. Paseo Colón y Brasil', lat:-34.6170, lng:-58.3815 },
    { id:'29_04', name:'Av. Paseo Colón y San Juan', lat:-34.6200, lng:-58.3825 },
    { id:'29_05', name:'Av. Paseo Colón y Garay', lat:-34.6240, lng:-58.3835 },
    { id:'29_06', name:'Av. Paseo Colón y Av. Independencia', lat:-34.6145, lng:-58.3805 },
    { id:'29_07', name:'Av. 9 de Julio y Belgrano', lat:-34.6110, lng:-58.3950 },
    { id:'29_08', name:'Av. 9 de Julio y Av. de Mayo', lat:-34.6045, lng:-58.3930 },
    { id:'29_09', name:'Av. 9 de Julio y Corrientes', lat:-34.5990, lng:-58.3910 },
    { id:'29_10', name:'Av. 9 de Julio y Córdoba', lat:-34.5945, lng:-58.3895 },
  ]},
  { id:'12', name:'Línea 12', company:'López Camelo', color:'#8e24aa', stops:[
    { id:'12_01', name:'Estación Once', lat:-34.6095, lng:-58.4080 },
    { id:'12_02', name:'Av. Rivadavia y Jujuy', lat:-34.6110, lng:-58.4120 },
    { id:'12_03', name:'Av. Rivadavia y Boedo', lat:-34.6140, lng:-58.4200 },
    { id:'12_04', name:'Av. Rivadavia y La Plata', lat:-34.6170, lng:-58.4280 },
    { id:'12_05', name:'Av. Rivadavia y Av. La Plata', lat:-34.6185, lng:-58.4320 },
    { id:'12_06', name:'Av. Rivadavia y Acoyte', lat:-34.6210, lng:-58.4380 },
    { id:'12_07', name:'Av. Rivadavia y Rio de Janeiro', lat:-34.6130, lng:-58.4160 },
    { id:'12_08', name:'Av. Rivadavia y Medrano', lat:-34.6195, lng:-58.4350 },
  ]},
  { id:'39', name:'Línea 39', company:'Transporte Palermo', color:'#ff9800', stops:[
    { id:'39_01', name:'Estación Palermo', lat:-34.5790, lng:-58.4280 },
    { id:'39_02', name:'Av. Santa Fe y Coronel Díaz', lat:-34.5820, lng:-58.4305 },
    { id:'39_03', name:'Av. Santa Fe y Tagle', lat:-34.5845, lng:-58.4330 },
    { id:'39_04', name:'Av. Santa Fe y Alcorta', lat:-34.5865, lng:-58.4360 },
    { id:'39_05', name:'Av. Santa Fe y Salguero', lat:-34.5835, lng:-58.4280 },
    { id:'39_06', name:'Av. Santa Fe y Dorrego', lat:-34.5800, lng:-58.4250 },
    { id:'39_07', name:'Av. Santa Fe y Godoy Cruz', lat:-34.5855, lng:-58.4345 },
  ]},
  { id:'110', name:'Línea 110', company:'Expreso CABA', color:'#00acc1', stops:[
    { id:'110_01', name:'Estación Constitución', lat:-34.6290, lng:-58.3820 },
    { id:'110_02', name:'Av. Brasil y Salta', lat:-34.6250, lng:-58.3845 },
    { id:'110_03', name:'Av. Brasil y Entre Ríos', lat:-34.6225, lng:-58.3870 },
    { id:'110_04', name:'Av. Brasil y Combate de los Pozos', lat:-34.6200, lng:-58.3895 },
    { id:'110_05', name:'Av. Brasil y Boedo', lat:-34.6170, lng:-58.3950 },
    { id:'110_06', name:'Av. San Juan y Boedo', lat:-34.6205, lng:-58.3980 },
    { id:'110_07', name:'Av. Independencia y Boedo', lat:-34.6140, lng:-58.3960 },
    { id:'110_08', name:'Estación Boedo (Línea E)', lat:-34.6110, lng:-58.3940 },
  ]},
  { id:'67', name:'Línea 67', company:'Micro Omnibus Norte', color:'#f44336', stops:[
    { id:'67_01', name:'Estación Congreso', lat:-34.6080, lng:-58.3990 },
    { id:'67_02', name:'Av. Callao y Av. Corrientes', lat:-34.5985, lng:-58.4010 },
    { id:'67_03', name:'Av. Callao y Lavalle', lat:-34.5950, lng:-58.3970 },
    { id:'67_04', name:'Av. Callao y Tucumán', lat:-34.5910, lng:-58.3930 },
    { id:'67_05', name:'Av. Callao y Quintana', lat:-34.5865, lng:-58.3890 },
    { id:'67_06', name:'Av. Callao y Alvear', lat:-34.5830, lng:-58.3860 },
    { id:'67_07', name:'Av. Callao y Las Heras', lat:-34.5790, lng:-58.3830 },
    { id:'67_08', name:'Av. Las Heras y Coronel Díaz', lat:-34.5770, lng:-58.3890 },
    { id:'67_09', name:'Av. Las Heras y Pueyrredón', lat:-34.5800, lng:-58.3940 },
    { id:'67_10', name:'Av. Las Heras y Bulnes', lat:-34.5815, lng:-58.3980 },
  ]},
];
```

---

## 8. FUNCIÓN DE DISTANCIA (Haversine)

```javascript
function haversine(lat1, lng1, lat2, lng2) {
  const R = 6371000;
  const a = Math.sin((lat2-lat1)*Math.PI/180/2)**2 
    + Math.cos(lat1*Math.PI/180) * Math.cos(lat2*Math.PI/180) 
    * Math.sin((lng2-lng1)*Math.PI/180/2)**2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}
```

---

## 9. REGLAS DE ESTILO

- Fondos oscuros (#0a1628), paneles blancos, acento naranja (#ff8c00)
- Sin frameworks CSS ni librerías de íconos (solo emojis)
- Sin TypeScript ni bundlers — JavaScript vanilla en un solo HTML
- Mobile-first, responsive, safe areas
- Touch targets >= 44px
- Mapa: Leaflet.js desde CDN
- Firestore: leer líneas al iniciar, cachear en localStorage
- El HTML debe funcionar standalone (sin build step)

---

## 10. ARCHIVOS DEL PROYECTO

El proyecto actual está en GitHub: https://github.com/juanmanuel2406/TPFinalAnalisisyMetodologia

La app está en `busalarm/index.html` y se deploya en Vercel automáticamente.

**Importante:** Generar un ÚNICO archivo `index.html` que contenga TODO (HTML + CSS + JS), listo para deployar en Vercel o Firebase Hosting. No usar create-react-app ni webpack ni nada que requiera build.

---

## INSTRUCCIÓN FINAL PARA LA IA

> Generá un archivo `index.html` completo (HTML + CSS + JavaScript) que implemente BusAlarm como una Progressive Web App con Firebase (Firestore + Auth). Debe tener: auth screen con login/register, home screen con mapa Leaflet interactivo con 7 líneas de colectivo y ~70 paradas, buscador con autocompletado, selección de origen/destino, seguimiento GPS en tiempo real con detección de parada actual y paradas restantes, alarma sonora+vibratoria+notificación al llegar, historial de viajes en Firestore, favoritos. Diseño mobile-first oscuro con acento naranja. Sin frameworks, sin build step, un solo archivo autónomo. Deployable en Vercel.

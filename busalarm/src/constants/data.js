const BUS_LINES = [
  {
    id: '60',
    name: 'Línea 60',
    stops: [
      { id: 's1', name: 'Av. Cabildo y Juramento', lat: -34.5591, lng: -58.4582 },
      { id: 's2', name: 'Av. Cabildo y Monroe', lat: -34.5535, lng: -58.4578 },
      { id: 's3', name: 'Av. Cabildo y Olazábal', lat: -34.5480, lng: -58.4572 },
      { id: 's4', name: 'Av. Cabildo y Congreso', lat: -34.5425, lng: -58.4566 },
      { id: 's5', name: 'Av. Cabildo y Juramento', lat: -34.5370, lng: -58.4560 },
      { id: 's6', name: 'Estación Belgrano C', lat: -34.5588, lng: -58.4495 },
      { id: 's7', name: 'Av. Crámer y Mendoza', lat: -34.5532, lng: -58.4490 },
      { id: 's8', name: 'Av. Crámer y Blanco Encalada', lat: -34.5476, lng: -58.4485 },
      { id: 's9', name: 'Av. del Libertador y Juramento', lat: -34.5572, lng: -58.4420 },
      { id: 's10', name: 'Av. del Libertador y Monroe', lat: -34.5518, lng: -58.4415 },
      { id: 's11', name: 'Av. del Libertador y Olazábal', lat: -34.5464, lng: -58.4410 },
      { id: 's12', name: 'Av. del Libertador y Congreso', lat: -34.5410, lng: -58.4405 },
    ],
  },
  {
    id: '152',
    name: 'Línea 152',
    stops: [
      { id: 's13', name: 'Facultad de Derecho', lat: -34.5825, lng: -58.3925 },
      { id: 's14', name: 'Av. Santa Fe y Pueyrredón', lat: -34.5870, lng: -58.3990 },
      { id: 's15', name: 'Av. Santa Fe y Callao', lat: -34.5895, lng: -58.4060 },
      { id: 's16', name: 'Av. Santa Fe y Cerrito', lat: -34.5910, lng: -58.4120 },
      { id: 's17', name: 'Av. Santa Fe y 9 de Julio', lat: -34.5930, lng: -58.4180 },
      { id: 's18', name: 'Av. Corrientes y Callao', lat: -34.5980, lng: -58.4050 },
      { id: 's19', name: 'Av. Corrientes y Maipú', lat: -34.5995, lng: -58.4120 },
      { id: 's20', name: 'Av. Corrientes y Florida', lat: -34.6005, lng: -58.4180 },
      { id: 's21', name: 'Av. de Mayo y 9 de Julio', lat: -34.6035, lng: -58.4160 },
      { id: 's22', name: 'Plaza de Mayo', lat: -34.6050, lng: -58.4200 },
    ],
  },
];

const DEFAULT_COORDS = { lat: -34.5750, lng: -58.4500 };

function findStopById(id) {
  for (const line of BUS_LINES) {
    for (const stop of line.stops) {
      if (stop.id === id) return stop;
    }
  }
  return null;
}

function haversineDistance(lat1, lng1, lat2, lng2) {
  const R = 6371000;
  const dLat = ((lat2 - lat1) * Math.PI) / 180;
  const dLng = ((lng2 - lng1) * Math.PI) / 180;
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos((lat1 * Math.PI) / 180) *
      Math.cos((lat2 * Math.PI) / 180) *
      Math.sin(dLng / 2) ** 2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

function findClosestStop(lat, lng) {
  let closest = null;
  let minDist = Infinity;
  for (const line of BUS_LINES) {
    for (const stop of line.stops) {
      const d = haversineDistance(lat, lng, stop.lat, stop.lng);
      if (d < minDist) { minDist = d; closest = { ...stop, lineId: line.id, lineName: line.name, distance: Math.round(d) }; }
    }
  }
  return closest;
}

export { BUS_LINES, DEFAULT_COORDS, findStopById, haversineDistance, findClosestStop };

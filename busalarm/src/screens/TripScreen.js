import React, { useState, useMemo } from 'react';
import { View, Text, TouchableOpacity, FlatList, StyleSheet, Alert } from 'react-native';
import MapView, { Marker, Polyline } from 'react-native-maps';
import { BUS_LINES, findStopById, haversineDistance } from '../constants/data';
import { getFavorites, saveFavorites, addToHistory } from '../services/storageService';
import * as Haptics from 'expo-haptics';

export default function TripScreen({ route, navigation }) {
  const { originStop: passedOrigin, prefillLine, prefillDest } = route.params || {};

  const [step, setStep] = useState('selectLine');
  const [selectedLineId, setSelectedLineId] = useState(prefillLine || null);
  const [originStop, setOriginStop] = useState(passedOrigin ? passedOrigin.id : null);
  const [destStop, setDestStop] = useState(null);

  const line = useMemo(() => BUS_LINES.find(l => l.id === selectedLineId), [selectedLineId]);

  function handleSelectLine(lineId) { setSelectedLineId(lineId); setStep('selectOrigin'); setOriginStop(null); setDestStop(null); }

  function handleSelectOrigin(stop) { setOriginStop(stop.id); Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success); setStep('selectDest'); }

  function handleSelectDest(stop) {
    if (stop.id === originStop) { Alert.alert('Aviso', 'El destino debe ser diferente al origen'); return; }
    setDestStop(stop.id); Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
    setStep('confirm');
  }

  function getStopIndex(id) { if (!line) return -1; return line.stops.findIndex(s => s.id === id); }

  const originIdx = getStopIndex(originStop);
  const destIdx = getStopIndex(destStop);
  const stopsBetween = useMemo(() => {
    if (originIdx === -1 || destIdx === -1) return [];
    const start = Math.min(originIdx, destIdx);
    const end = Math.max(originIdx, destIdx);
    return line.stops.slice(start, end + 1);
  }, [originIdx, destIdx, line]);
  const stopCount = Math.abs(destIdx - originIdx);

  const originData = findStopById(originStop);
  const destData = findStopById(destStop);
  const routeDistance = useMemo(() => {
    if (originData && destData) return haversineDistance(originData.lat, originData.lng, destData.lat, destData.lng);
    return 0;
  }, [originData, destData]);

  async function handleStartTrip() {
    try {
      await addToHistory({
        lineId: selectedLineId, lineName: line?.name,
        originId: originStop, originName: originData?.name,
        destId: destStop, destName: destData?.name,
        stopCount, distance: Math.round(routeDistance),
      });
    } catch (_) {}
    navigation.replace('Tracking', {
      lineId: selectedLineId, lineName: line?.name,
      originStop: originData, destStop: destData,
      stops: line ? line.stops : [],
      originIdx, destIdx, stopCount, routeDistance,
    });
  }

  async function handleSaveFavorite() {
    const favs = await getFavorites();
    favs.push({ lineId: selectedLineId, destId: destStop, name: `${line?.name} → ${destData?.name}` });
    await saveFavorites(favs);
    Alert.alert('Guardado', 'Viaje agregado a favoritos');
  }

  const stopsList = line?.stops || [];

  if (step === 'selectLine') {
    return (
      <View style={styles.container}>
        <Text style={styles.title}>Elegí una línea</Text>
        {BUS_LINES.map(l => (
          <TouchableOpacity key={l.id} style={styles.lineCard} onPress={() => handleSelectLine(l.id)}>
            <Text style={styles.lineCardName}>{l.name}</Text>
            <Text style={styles.lineCardStops}>{l.stops.length} paradas</Text>
          </TouchableOpacity>
        ))}
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>{line?.name}</Text>
        <Text style={styles.subtitle}>{step === 'selectOrigin' ? 'Elegí tu parada de ORIGEN' : step === 'selectDest' ? 'Elegí tu parada de DESTINO' : 'Confirmar viaje'}</Text>
      </View>

      <MapView style={styles.map} initialRegion={{
        latitude: stopsList.length > 0 ? stopsList[Math.floor(stopsList.length / 2)].lat : -34.575,
        longitude: stopsList.length > 0 ? stopsList[Math.floor(stopsList.length / 2)].lng : -58.450,
        latitudeDelta: 0.05, longitudeDelta: 0.05,
      }}>
        {stopsBetween.length > 1 && <Polyline coordinates={stopsBetween.map(s => ({ latitude: s.lat, longitude: s.lng }))} strokeColor="#ff8c00" strokeWidth={3} />}
        {stopsList.map(s => (
          <Marker key={s.id} coordinate={{ latitude: s.lat, longitude: s.lng }}
            pinColor={s.id === originStop ? '#4caf50' : s.id === destStop ? '#f44336' : '#0a1628'}
            onPress={() => step === 'selectOrigin' ? handleSelectOrigin(s) : step === 'selectDest' ? handleSelectDest(s) : {}} />
        ))}
      </MapView>

      {step === 'confirm' && originData && destData && (
        <View style={styles.confirmBox}>
          <Text style={styles.confirmTitle}>Resumen del viaje</Text>
          <View style={styles.confirmRow}><Text style={styles.confirmLabel}>Origen:</Text><Text style={styles.confirmValue}>{originData.name}</Text></View>
          <View style={styles.confirmRow}><Text style={styles.confirmLabel}>Destino:</Text><Text style={styles.confirmValue}>{destData.name}</Text></View>
          <View style={styles.confirmRow}><Text style={styles.confirmLabel}>Paradas:</Text><Text style={styles.confirmValue}>{stopCount} paradas</Text></View>
          <View style={styles.confirmRow}><Text style={styles.confirmLabel}>Distancia:</Text><Text style={styles.confirmValue}>{Math.round(routeDistance)} m</Text></View>
          <View style={styles.confirmButtons}>
            <TouchableOpacity style={styles.startBtn} onPress={handleStartTrip}><Text style={styles.startBtnText}>Iniciar viaje</Text></TouchableOpacity>
            <TouchableOpacity style={styles.favBtn} onPress={handleSaveFavorite}><Text style={styles.favBtnText}>★ Guardar</Text></TouchableOpacity>
          </View>
        </View>
      )}

      <TouchableOpacity style={styles.backBtn} onPress={() => navigation.goBack()}><Text style={styles.backBtnText}>← Volver</Text></TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fff' },
  header: { padding: 16, paddingTop: 50, backgroundColor: '#0a1628' },
  title: { fontSize: 22, fontWeight: '800', color: '#0a1628', paddingHorizontal: 16, paddingTop: 50 },
  subtitle: { fontSize: 14, color: '#ff8c00', fontWeight: '600', marginTop: 4, paddingHorizontal: 16 },
  map: { flex: 1 },
  lineCard: { backgroundColor: '#f8f9fc', marginHorizontal: 16, marginVertical: 6, padding: 18, borderRadius: 12, borderWidth: 1, borderColor: '#e8ecf0' },
  lineCardName: { fontSize: 18, fontWeight: '700' },
  lineCardStops: { fontSize: 13, color: '#888', marginTop: 4 },
  confirmBox: { position: 'absolute', bottom: 100, left: 16, right: 16, backgroundColor: '#fff', borderRadius: 16, padding: 20, shadowColor: '#000', shadowOffset: { width: 0, height: 4 }, shadowOpacity: 0.15, shadowRadius: 16, elevation: 8 },
  confirmTitle: { fontSize: 18, fontWeight: '800', marginBottom: 12, color: '#0a1628' },
  confirmRow: { flexDirection: 'row', justifyContent: 'space-between', paddingVertical: 6, borderBottomWidth: 1, borderBottomColor: '#f0f0f0' },
  confirmLabel: { fontSize: 14, color: '#888' },
  confirmValue: { fontSize: 14, fontWeight: '600', color: '#0a1628' },
  confirmButtons: { flexDirection: 'row', gap: 10, marginTop: 16 },
  startBtn: { flex: 1, backgroundColor: '#ff8c00', borderRadius: 10, padding: 14, alignItems: 'center' },
  startBtnText: { color: '#fff', fontWeight: '700', fontSize: 16 },
  favBtn: { backgroundColor: '#f0f0f0', borderRadius: 10, padding: 14, paddingHorizontal: 20 },
  favBtnText: { color: '#333', fontWeight: '600', fontSize: 16 },
  backBtn: { position: 'absolute', top: 50, left: 16, backgroundColor: 'rgba(0,0,0,0.5)', borderRadius: 8, padding: 8, paddingHorizontal: 14 },
  backBtnText: { color: '#fff', fontWeight: '600' },
});

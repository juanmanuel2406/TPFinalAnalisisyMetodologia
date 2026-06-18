import React, { useEffect, useState, useRef } from 'react';
import { View, Text, TouchableOpacity, StyleSheet, Dimensions, Alert } from 'react-native';
import MapView, { Marker, Polyline } from 'react-native-maps';
import { haversineDistance } from '../constants/data';
import { requestPermissions, getCurrentPosition, startWatching, stopWatching } from '../services/locationService';
import * as Notifications from 'expo-notifications';
import * as Haptics from 'expo-haptics';
import { Audio } from 'expo-av';

const { width } = Dimensions.get('window');

export default function TrackingScreen({ route, navigation }) {
  const { lineId, lineName, originStop, destStop, stops, originIdx, destIdx } = route.params;

  const mapRef = useRef(null);
  const soundRef = useRef(null);
  const [currentStop, setCurrentStop] = useState(null);
  const [tripStatus, setTripStatus] = useState('traveling');
  const [distanceToDest, setDistanceToDest] = useState(0);
  const [prevStopIndex, setPrevStopIndex] = useState(originIdx);
  const alarmTriggered = useRef(false);

  useEffect(() => {
    Notifications.setNotificationHandler({
      handleNotification: async () => ({ shouldShowAlert: true, shouldPlaySound: true, shouldSetBadge: false }),
    });
    Notifications.requestPermissionsAsync();
  }, []);

  async function playAlarmSound() {
    try {
      const { sound } = await Audio.Sound.createAsync(
        { uri: 'https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg' },
        { shouldPlay: true, volume: 1.0, isLooping: true }
      );
      soundRef.current = sound;
      await sound.playAsync();
    } catch (_) {}
  }

  async function stopAlarmSound() {
    try { if (soundRef.current) { await soundRef.current.stopAsync(); await soundRef.current.unloadAsync(); soundRef.current = null; } } catch (_) {}
  }

  useEffect(() => {
    let mounted = true;
    (async () => {
      const granted = await requestPermissions();
      if (!granted) { Alert.alert('Error', 'Sin permisos de ubicación'); return; }

      startWatching((data) => {
        if (!mounted) return;
        const closest = data.closestStop;
        if (closest) {
          setCurrentStop(closest);
          const cIdx = stops.findIndex(s => s.id === closest.id);
          if (cIdx >= 0) setPrevStopIndex(cIdx);

          const d = haversineDistance(data.lat, data.lng, destStop.lat, destStop.lng);
          setDistanceToDest(Math.round(d));

          const destIdx2 = stops.findIndex(s => s.id === destStop.id);
          if (!alarmTriggered.current && (cIdx === destIdx2 - 1 || cIdx === destIdx2 || d < 100)) {
            triggerAlarm();
            alarmTriggered.current = true;
          }
        }
      }, 3000);
    })();
    return () => { mounted = false; stopWatching(); stopAlarmSound(); };
  }, []);

  async function triggerAlarm() {
    try {
      setTripStatus('arriving');
      await playAlarmSound();
      for (let i = 0; i < 5; i++) { await Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Heavy); await new Promise(r => setTimeout(r, 300)); }
      await Notifications.scheduleNotificationAsync({
        content: { title: '🔔 ¡Preparate para bajar!', body: `Estás llegando a ${destStop.name}`, sound: 'default', priority: Notifications.AndroidNotificationPriority.HIGH },
        trigger: null,
      });
      Alert.alert('🔔 ¡Preparate para bajar!', `Estás llegando a ${destStop.name}`, [
        { text: 'Llegué', onPress: () => { setTripStatus('completed'); stopAlarmSound(); stopWatching(); } },
      ]);
    } catch (_) {}
  }

  function handleFinishTrip() {
    stopWatching();
    stopAlarmSound();
    navigation.replace('Home');
  }

  const tripCoords = stops.slice(Math.min(originIdx, destIdx), Math.max(originIdx, destIdx) + 1).map(s => ({ latitude: s.lat, longitude: s.lng }));

  return (
    <View style={styles.container}>
      <MapView ref={mapRef} style={styles.map} initialRegion={{
        latitude: originStop.lat, longitude: originStop.lng,
        latitudeDelta: 0.03, longitudeDelta: 0.03 * (width / 1334),
      }} showsUserLocation>
        <Marker coordinate={{ latitude: originStop.lat, longitude: originStop.lng }} pinColor="#4caf50" title="Origen" />
        <Marker coordinate={{ latitude: destStop.lat, longitude: destStop.lng }} pinColor="#f44336" title="Destino" />
        {tripCoords.length > 1 && <Polyline coordinates={tripCoords} strokeColor="#ff8c00" strokeWidth={3} />}
        {currentStop && <Marker coordinate={{ latitude: currentStop.lat, longitude: currentStop.lng }} pinColor="#2196f3" title={currentStop.name} />}
      </MapView>

      <View style={styles.statusOverlay}>
        <View style={styles.statusHeader}>
          <View>
            <Text style={styles.lineName}>{lineName}</Text>
            <Text style={styles.statusText}>
              {tripStatus === 'traveling' ? '🟢 Viajando' : tripStatus === 'arriving' ? '🟠 ¡Llegando!' : '✅ Completado'}
            </Text>
          </View>
          <TouchableOpacity onPress={() => { stopWatching(); stopAlarmSound(); navigation.replace('Home'); }}>
            <Text style={styles.closeBtn}>✕</Text>
          </TouchableOpacity>
        </View>

        <View style={styles.infoGrid}>
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Parada actual</Text>
            <Text style={styles.infoValue}>{currentStop?.name || 'Esperando...'}</Text>
          </View>
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Destino</Text>
            <Text style={styles.infoValue}>{destStop.name}</Text>
          </View>
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Distancia al destino</Text>
            <Text style={[styles.infoValue, tripStatus === 'arriving' && { color: '#f44336', fontWeight: '800' }]}>
              {distanceToDest > 1000 ? `${(distanceToDest / 1000).toFixed(1)} km` : `${distanceToDest} m`}
            </Text>
          </View>
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Paradas restantes</Text>
            <Text style={styles.infoValue}>
              {destIdx >= 0 && prevStopIndex >= 0 ? Math.max(0, destIdx - prevStopIndex) : '—'}
            </Text>
          </View>
        </View>

        {tripStatus === 'arriving' && (
          <View style={styles.arrivingBanner}>
            <Text style={styles.arrivingText}>🔔 ¡Preparate para bajar!</Text>
          </View>
        )}

        {tripStatus === 'completed' ? (
          <TouchableOpacity style={styles.finishBtn} onPress={handleFinishTrip}>
            <Text style={styles.finishBtnText}>✓ Viaje completado — Volver al inicio</Text>
          </TouchableOpacity>
        ) : null}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0a1628' },
  map: { flex: 1 },
  statusOverlay: { position: 'absolute', bottom: 0, left: 0, right: 0, backgroundColor: '#fff', borderTopLeftRadius: 24, borderTopRightRadius: 24, padding: 20, paddingBottom: 36, shadowColor: '#000', shadowOffset: { width: 0, height: -4 }, shadowOpacity: 0.15, shadowRadius: 16, elevation: 8 },
  statusHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 16 },
  lineName: { fontSize: 20, fontWeight: '800', color: '#0a1628' },
  statusText: { fontSize: 14, fontWeight: '600', marginTop: 4 },
  closeBtn: { fontSize: 20, color: '#888', padding: 4, fontWeight: '700' },
  infoGrid: { flexDirection: 'row', flexWrap: 'wrap', marginBottom: 8 },
  infoItem: { width: '50%', paddingVertical: 8, paddingRight: 12 },
  infoLabel: { fontSize: 11, color: '#888', fontWeight: '600', textTransform: 'uppercase' },
  infoValue: { fontSize: 15, fontWeight: '600', color: '#0a1628', marginTop: 2 },
  arrivingBanner: { backgroundColor: '#fff3e0', borderRadius: 10, padding: 14, marginVertical: 8, borderWidth: 1, borderColor: '#ff8c00' },
  arrivingText: { fontSize: 16, fontWeight: '700', color: '#e65100', textAlign: 'center' },
  finishBtn: { backgroundColor: '#4caf50', borderRadius: 12, padding: 16, alignItems: 'center', marginTop: 8 },
  finishBtnText: { color: '#fff', fontSize: 16, fontWeight: '700' },
});

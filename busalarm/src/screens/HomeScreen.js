import React, { useEffect, useState, useRef } from 'react';
import { View, Text, TextInput, FlatList, TouchableOpacity, StyleSheet, Dimensions, Alert } from 'react-native';
import MapView, { Marker, Callout } from 'react-native-maps';
import * as Location from 'expo-location';
import { BUS_LINES, findClosestStop } from '../constants/data';
import { getFavorites } from '../services/storageService';

const { width, height } = Dimensions.get('window');
const ASPECT_RATIO = width / height;

export default function HomeScreen({ navigation }) {
  const mapRef = useRef(null);
  const [region, setRegion] = useState({ latitude: -34.5750, longitude: -58.4500, latitudeDelta: 0.05, longitudeDelta: 0.05 * ASPECT_RATIO });
  const [userLocation, setUserLocation] = useState(null);
  const [nearbyStops, setNearbyStops] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [selectedLine, setSelectedLine] = useState(null);
  const [favorites, setFavorites] = useState([]);

  useEffect(() => { (async () => {
    const { status } = await Location.requestForegroundPermissionsAsync();
    if (status !== 'granted') { Alert.alert('Permiso denegado', 'Necesitamos acceso a tu ubicación'); return; }
    const loc = await Location.getCurrentPositionAsync({});
    const pos = { latitude: loc.coords.latitude, longitude: loc.coords.longitude };
    setUserLocation(pos);
    setRegion({ ...pos, latitudeDelta: 0.03, longitudeDelta: 0.03 * ASPECT_RATIO });

    const closest = findClosestStop(loc.coords.latitude, loc.coords.longitude);
    if (closest) setNearbyStops([closest]);
    const favs = await getFavorites();
    setFavorites(favs);
  })(); }, []);

  useEffect(() => {
    if (searchQuery.trim().length < 1) { setSearchResults([]); return; }
    const q = searchQuery.toLowerCase();
    const results = [];
    for (const line of BUS_LINES) {
      for (const stop of line.stops) {
        if (stop.name.toLowerCase().includes(q)) results.push({ ...stop, lineId: line.id, lineName: line.name });
      }
    }
    setSearchResults(results.slice(0, 10));
  }, [searchQuery]);

  function focusStop(stop) {
    setRegion({ latitude: stop.lat, longitude: stop.lng, latitudeDelta: 0.015, longitudeDelta: 0.015 * ASPECT_RATIO });
    mapRef.current?.animateToRegion({ latitude: stop.lat, longitude: stop.lng, latitudeDelta: 0.015, longitudeDelta: 0.015 * ASPECT_RATIO }, 500);
    setSearchQuery('');
  }

  function startTrip(stop) {
    navigation.navigate('Trip', { originStop: stop });
  }

  const allStops = selectedLine
    ? BUS_LINES.find(l => l.id === selectedLine)?.stops || []
    : BUS_LINES.flatMap(l => l.stops.map(s => ({ ...s, lineId: l.id, lineName: l.name })));

  return (
    <View style={styles.container}>
      {/* MAP */}
      <MapView ref={mapRef} style={styles.map} region={region} onRegionChangeComplete={setRegion} showsUserLocation>
        {allStops.map(stop => (
          <Marker key={stop.id} coordinate={{ latitude: stop.lat, longitude: stop.lng }} pinColor={selectedLine ? '#ff8c00' : '#0a1628'}>
            <Callout onPress={() => startTrip(stop)}>
              <View style={styles.callout}><Text style={styles.calloutTitle}>{stop.name}</Text><Text style={styles.calloutLine}>{stop.lineName || ''}</Text><Text style={styles.calloutAction}>Tocar para viajar →</Text></View>
            </Callout>
          </Marker>
        ))}
        {nearbyStops.map(s => s && (
          <Marker key={'near-' + s.id} coordinate={{ latitude: s.lat, longitude: s.lng }} pinColor="#4caf50">
            <Callout><View style={styles.callout}><Text style={styles.calloutTitle}>{s.name}</Text><Text style={styles.calloutNearby}>A {s.distance}m</Text></View></Callout>
          </Marker>
        ))}
      </MapView>

      {/* SEARCH BAR */}
      <View style={styles.searchContainer}>
        <TextInput style={styles.searchInput} placeholder="Buscar parada por nombre..." placeholderTextColor="#888" value={searchQuery} onChangeText={setSearchQuery} />
      </View>
      {searchResults.length > 0 && (
        <View style={styles.searchResults}>
          <FlatList data={searchResults} keyExtractor={item => item.id} renderItem={({ item }) => (
            <TouchableOpacity style={styles.searchItem} onPress={() => focusStop(item)}>
              <Text style={styles.searchItemName}>{item.name}</Text>
              <Text style={styles.searchItemLine}>{item.lineName}</Text>
            </TouchableOpacity>
          )} />
        </View>
      )}

      {/* LINE SELECTOR */}
      <View style={styles.lineSelector}>
        <Text style={styles.lineLabel}>Línea:</Text>
        {BUS_LINES.map(line => (
          <TouchableOpacity key={line.id} style={[styles.lineChip, selectedLine === line.id && styles.lineChipActive]} onPress={() => setSelectedLine(selectedLine === line.id ? null : line.id)}>
            <Text style={[styles.lineChipText, selectedLine === line.id && styles.lineChipTextActive]}>{line.name}</Text>
          </TouchableOpacity>
        ))}
        {selectedLine && <TouchableOpacity onPress={() => setSelectedLine(null)}><Text style={styles.clearFilter}>X</Text></TouchableOpacity>}
      </View>

      {/* QUICK ACTIONS */}
      <View style={styles.quickActions}>
        <TouchableOpacity style={styles.qaButton} onPress={() => navigation.navigate('History')}>
          <Text style={styles.qaIcon}>📋</Text>
          <Text style={styles.qaText}>Historial</Text>
        </TouchableOpacity>
        {favorites.length > 0 && (
          <TouchableOpacity style={styles.qaButton} onPress={() => {
            const fav = favorites[0];
            navigation.navigate('Trip', { originStop: null, prefillLine: fav.lineId, prefillDest: fav.destId });
          }}>
            <Text style={styles.qaIcon}>⭐</Text>
            <Text style={styles.qaText}>Favoritos</Text>
          </TouchableOpacity>
        )}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  map: { flex: 1 },
  callout: { padding: 8, minWidth: 140 },
  calloutTitle: { fontWeight: '700', fontSize: 14 },
  calloutLine: { color: '#666', fontSize: 12, marginTop: 2 },
  calloutAction: { color: '#ff8c00', fontWeight: '600', fontSize: 12, marginTop: 4 },
  calloutNearby: { color: '#4caf50', fontSize: 12, fontWeight: '600', marginTop: 2 },
  searchContainer: { position: 'absolute', top: 50, left: 16, right: 16 },
  searchInput: { backgroundColor: '#fff', borderRadius: 12, padding: 14, fontSize: 16, shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1, shadowRadius: 8, elevation: 4 },
  searchResults: { position: 'absolute', top: 100, left: 16, right: 16, backgroundColor: '#fff', borderRadius: 12, maxHeight: 250, shadowColor: '#000', shadowOffset: { width: 0, height: 4 }, shadowOpacity: 0.15, shadowRadius: 12, elevation: 6 },
  searchItem: { padding: 14, borderBottomWidth: 1, borderBottomColor: '#f0f0f0' },
  searchItemName: { fontSize: 15, fontWeight: '600' },
  searchItemLine: { fontSize: 12, color: '#888', marginTop: 2 },
  lineSelector: { position: 'absolute', bottom: 100, left: 16, right: 16, flexDirection: 'row', alignItems: 'center', backgroundColor: '#fff', borderRadius: 12, padding: 10, shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1, shadowRadius: 8, elevation: 4 },
  lineLabel: { fontSize: 13, fontWeight: '700', color: '#333', marginRight: 8 },
  lineChip: { backgroundColor: '#f0f0f0', borderRadius: 20, paddingHorizontal: 14, paddingVertical: 6, marginRight: 8 },
  lineChipActive: { backgroundColor: '#0a1628' },
  lineChipText: { fontSize: 13, color: '#333' },
  lineChipTextActive: { color: '#fff' },
  clearFilter: { fontSize: 16, color: '#999', marginLeft: 4, fontWeight: '700' },
  quickActions: { position: 'absolute', bottom: 160, right: 16, gap: 8 },
  qaButton: { backgroundColor: '#0a1628', borderRadius: 12, padding: 12, alignItems: 'center', minWidth: 64, shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.2, shadowRadius: 8, elevation: 4 },
  qaIcon: { fontSize: 20 },
  qaText: { color: '#fff', fontSize: 11, marginTop: 2, fontWeight: '600' },
});

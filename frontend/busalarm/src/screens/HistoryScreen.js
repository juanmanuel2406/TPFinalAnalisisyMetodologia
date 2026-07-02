import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, TouchableOpacity, StyleSheet } from 'react-native';
import { getHistory } from '../services/storageService';

export default function HistoryScreen({ navigation }) {
  const [history, setHistory] = useState([]);
  useEffect(() => { (async () => setHistory(await getHistory()))(); }, []);

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}><Text style={styles.backBtn}>←</Text></TouchableOpacity>
        <Text style={styles.title}>Historial de viajes</Text>
      </View>
      {history.length === 0 ? (
        <View style={styles.empty}><Text style={styles.emptyText}>Todavía no hiciste ningún viaje</Text></View>
      ) : (
        <FlatList data={history} keyExtractor={(_, i) => String(i)} renderItem={({ item }) => (
          <View style={styles.card}>
            <Text style={styles.cardLine}>{item.lineName}</Text>
            <Text style={styles.cardRoute}>{item.originName} → {item.destName}</Text>
            <Text style={styles.cardStats}>{item.stopCount} paradas · {item.distance}m</Text>
            <Text style={styles.cardDate}>{new Date(item.timestamp).toLocaleDateString('es-AR', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })}</Text>
          </View>
        )} />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f8f9fc' },
  header: { flexDirection: 'row', alignItems: 'center', padding: 16, paddingTop: 50, backgroundColor: '#0a1628' },
  backBtn: { fontSize: 24, color: '#fff', marginRight: 12 },
  title: { fontSize: 20, fontWeight: '800', color: '#fff' },
  empty: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  emptyText: { fontSize: 16, color: '#888' },
  card: { backgroundColor: '#fff', marginHorizontal: 16, marginVertical: 6, padding: 16, borderRadius: 12, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.05, shadowRadius: 4, elevation: 2 },
  cardLine: { fontSize: 16, fontWeight: '700', color: '#0a1628' },
  cardRoute: { fontSize: 14, color: '#555', marginTop: 4 },
  cardStats: { fontSize: 12, color: '#888', marginTop: 4 },
  cardDate: { fontSize: 11, color: '#aaa', marginTop: 4 },
});

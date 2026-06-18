import AsyncStorage from '@react-native-async-storage/async-storage';

const KEYS = {
  USER: '@busalarm_user',
  TOKEN: '@busalarm_token',
  FAVORITES: '@busalarm_favorites',
  HISTORY: '@busalarm_history',
  PREFERENCES: '@busalarm_preferences',
};

async function saveUser(user) { await AsyncStorage.setItem(KEYS.USER, JSON.stringify(user)); }
async function getUser() { const d = await AsyncStorage.getItem(KEYS.USER); return d ? JSON.parse(d) : null; }
async function saveToken(token) { await AsyncStorage.setItem(KEYS.TOKEN, token); }
async function getToken() { return await AsyncStorage.getItem(KEYS.TOKEN); }
async function clearAuth() { await AsyncStorage.multiRemove([KEYS.USER, KEYS.TOKEN]); }

async function saveFavorites(favs) { await AsyncStorage.setItem(KEYS.FAVORITES, JSON.stringify(favs)); }
async function getFavorites() { const d = await AsyncStorage.getItem(KEYS.FAVORITES); return d ? JSON.parse(d) : []; }

async function saveHistory(history) { await AsyncStorage.setItem(KEYS.HISTORY, JSON.stringify(history)); }
async function getHistory() { const d = await AsyncStorage.getItem(KEYS.HISTORY); return d ? JSON.parse(d) : []; }

async function addToHistory(entry) {
  const h = await getHistory();
  h.unshift({ ...entry, timestamp: Date.now() });
  if (h.length > 20) h.length = 20;
  await saveHistory(h);
}

async function savePreferences(prefs) { await AsyncStorage.setItem(KEYS.PREFERENCES, JSON.stringify(prefs)); }
async function getPreferences() { const d = await AsyncStorage.getItem(KEYS.PREFERENCES); return d ? JSON.parse(d) : { sound: true, vibration: true, radius: 500 }; }

export { saveUser, getUser, saveToken, getToken, clearAuth, saveFavorites, getFavorites, saveHistory, getHistory, addToHistory, savePreferences, getPreferences };

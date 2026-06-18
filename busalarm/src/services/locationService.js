import * as Location from 'expo-location';
import { findClosestStop } from '../constants/data';

let locationSubscription = null;
let watchCallback = null;

async function requestPermissions() {
  const { status } = await Location.requestForegroundPermissionsAsync();
  if (status !== 'granted') {
    const bg = await Location.requestBackgroundPermissionsAsync();
    return bg.status === 'granted';
  }
  return true;
}

async function getCurrentPosition() {
  const loc = await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.High });
  return { lat: loc.coords.latitude, lng: loc.coords.longitude };
}

function startWatching(callback, interval = 5000) {
  watchCallback = callback;
  locationSubscription = Location.watchPositionAsync(
    { accuracy: Location.Accuracy.High, timeInterval: interval, distanceInterval: 10 },
    (loc) => {
      const pos = { lat: loc.coords.latitude, lng: loc.coords.longitude };
      const closest = findClosestStop(pos.lat, pos.lng);
      if (watchCallback) watchCallback({ ...pos, closestStop: closest });
    }
  );
}

function stopWatching() {
  if (locationSubscription) {
    locationSubscription.then(sub => sub.remove());
    locationSubscription = null;
  }
  watchCallback = null;
}

export { requestPermissions, getCurrentPosition, startWatching, stopWatching };

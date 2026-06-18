import React, { useState } from 'react';
import { View, Text, TextInput, TouchableOpacity, StyleSheet, Alert, KeyboardAvoidingView, Platform } from 'react-native';
import { saveUser, saveToken } from '../services/storageService';

export default function RegisterScreen({ navigation }) {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  async function handleRegister() {
    if (!name.trim() || !email.trim() || !password.trim()) { Alert.alert('Error', 'Completá todos los campos'); return; }
    if (password.length < 6) { Alert.alert('Error', 'La contraseña debe tener al menos 6 caracteres'); return; }
    try {
      await saveUser({ name: name.trim(), email: email.trim() });
      await saveToken('mock-token-' + Date.now());
      navigation.replace('Home');
    } catch (e) { Alert.alert('Error', 'No se pudo registrar'); }
  }

  return (
    <KeyboardAvoidingView style={styles.container} behavior={Platform.OS === 'ios' ? 'padding' : 'height'}>
      <View style={styles.header}>
        <Text style={styles.logo}>Bus<span style={styles.logoAccent}>Alarm</span></Text>
        <Text style={styles.subtitle}>Crear cuenta</Text>
      </View>
      <View style={styles.form}>
        <TextInput style={styles.input} placeholder="Nombre completo" placeholderTextColor="#888" value={name} onChangeText={setName} />
        <TextInput style={styles.input} placeholder="Email" placeholderTextColor="#888" value={email} onChangeText={setEmail} autoCapitalize="none" keyboardType="email-address" />
        <TextInput style={styles.input} placeholder="Contraseña (mín. 6 caracteres)" placeholderTextColor="#888" value={password} onChangeText={setPassword} secureTextEntry />
        <TouchableOpacity style={styles.button} onPress={handleRegister}>
          <Text style={styles.buttonText}>Crear cuenta</Text>
        </TouchableOpacity>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <Text style={styles.link}>Ya tengo cuenta — Iniciar sesión</Text>
        </TouchableOpacity>
      </View>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0a1628', justifyContent: 'center', padding: 24 },
  header: { alignItems: 'center', marginBottom: 40 },
  logo: { fontSize: 36, fontWeight: '800', color: '#fff' },
  logoAccent: { color: '#ff8c00' },
  subtitle: { fontSize: 16, color: 'rgba(255,255,255,0.6)', marginTop: 8 },
  form: { gap: 14 },
  input: { backgroundColor: 'rgba(255,255,255,0.08)', borderRadius: 10, padding: 16, fontSize: 16, color: '#fff', borderWidth: 1, borderColor: 'rgba(255,255,255,0.1)' },
  button: { backgroundColor: '#ff8c00', borderRadius: 10, padding: 16, alignItems: 'center', marginTop: 8 },
  buttonText: { color: '#fff', fontSize: 16, fontWeight: '700' },
  link: { color: 'rgba(255,255,255,0.5)', textAlign: 'center', marginTop: 16, fontSize: 14 },
});

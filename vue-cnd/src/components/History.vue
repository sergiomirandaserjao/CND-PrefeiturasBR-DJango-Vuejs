<template>
  <div>
    <h2>Histórico de Consultas</h2>
    <button @click="load">Atualizar</button>
    <table v-if="logs.length" border="1" cellpadding="6" style="margin-top:10px; border-collapse:collapse;">
      <tr><th>ID</th><th>Cidade</th><th>Status</th><th>IP</th><th>Data/Hora</th></tr>
      <tr v-for="l in logs" :key="l.id">
        <td>{{ l.id }}</td>
        <td>{{ l.cidade }}</td>
        <td>{{ l.status }}</td>
        <td>{{ l.ip_usuario }}</td>
        <td>{{ l.data_hora }}</td>
      </tr>
    </table>
    <div style="margin-top:10px"><router-link to="/">← Voltar</router-link></div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../services/api'

const logs = ref([])

async function load(){
  try{
    const res = await api.get('/api/logs/')
    logs.value = res.data
  }catch(e){
    alert('Erro ao carregar histórico')
  }
}

load()
</script>

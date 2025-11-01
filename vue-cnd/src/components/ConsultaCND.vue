<template>
  <div>
    <label for="cidade">Cidade:</label>
    <select v-model="cidade" id="cidade">
      <option value="">-- escolha --</option>
      <option value="sao_paulo">São Paulo</option>
      <option value="curitiba">Curitiba</option>
      <option value="porto_alegre">Porto Alegre</option>
    </select>
    <button @click="consultar" :disabled="!cidade" style="margin-left:10px">Consultar</button>

    <div v-if="resultado" style="margin-top:20px; background:#f3f3f3; padding:12px; border-radius:6px;">
      <h3>Resultado</h3>
      <pre>{{ resultado }}</pre>
      <button @click="baixar" style="margin-top:10px">Baixar PDF</button>
    </div>

    <div style="margin-top:20px">
      <router-link to="/history">Ver Histórico de Consultas</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../services/api'

const cidade = ref('')
const resultado = ref(null)

async function consultar(){
  resultado.value = null
  try{
    const res = await api.get(`/api/cnd/${cidade.value}/`)
    resultado.value = res.data
  }catch(e){
    alert('Erro ao consultar CND')
  }
}

async function baixar(){
  try{
    const res = await api.post(`/api/cnd/download/${cidade.value}/`)
    const pdfUrl = res.data.pdf_url
    if(!pdfUrl){ alert('PDF não disponível'); return }
    const blobResp = await fetch(pdfUrl)
    const blob = await blobResp.blob()
    const link = document.createElement('a')
    link.href = URL.createObjectURL(blob)
    link.download = `CND-${cidade.value}.pdf`
    link.click()
  }catch(e){
    alert('Erro ao solicitar download')
  }
}
</script>

import axios from 'axios'

// API helper - Vue dev server proxies /api to Django (see vite.config.js)
export default axios.create({
  baseURL: '',
  timeout: 8000
})

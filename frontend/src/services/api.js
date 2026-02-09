import axios from 'axios'

const API_BASE_URL = '/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const documentAPI = {
  upload: async (file) => {
    const formData = new FormData()
    formData.append('file', file)
    
    try {
      const response = await api.post('/documents/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        timeout: 60000, // 60 second timeout for large files
      })
      return response.data
    } catch (error) {
      console.error('Upload error:', error)
      if (error.response) {
        // Server responded with error
        throw new Error(error.response.data?.detail || error.response.data?.message || 'Upload failed')
      } else if (error.request) {
        // Request made but no response
        throw new Error('No response from server. Is the backend running?')
      } else {
        // Something else happened
        throw new Error(error.message || 'Upload failed')
      }
    }
  },
  
  list: async () => {
    const response = await api.get('/documents/')
    return response.data
  },
  
  get: async (documentId) => {
    const response = await api.get(`/documents/${documentId}`)
    return response.data
  },
  
  delete: async (documentId) => {
    const response = await api.delete(`/documents/${documentId}`)
    return response.data
  },
}

export const chatAPI = {
  ask: async (documentId, question, conversationId = null) => {
    const response = await api.post('/chat/ask', {
      document_id: documentId,
      question,
      conversation_id: conversationId,
    })
    return response.data
  },
  
  summarize: async (documentId) => {
    const response = await api.post('/chat/summarize', {
      document_id: documentId,
    })
    return response.data
  },
  
  getConversations: async (documentId = null) => {
    const params = documentId ? { document_id: documentId } : {}
    const response = await api.get('/chat/conversations', { params })
    return response.data
  },
  
  getConversation: async (conversationId) => {
    const response = await api.get(`/chat/conversations/${conversationId}`)
    return response.data
  },
}

export default api

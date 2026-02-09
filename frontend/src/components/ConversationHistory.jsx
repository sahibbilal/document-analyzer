import React, { useState, useEffect } from 'react'
import { chatAPI } from '../services/api'
import './ConversationHistory.css'

const ConversationHistory = ({ document, selectedConversationId, onSelectConversation }) => {
  const [conversations, setConversations] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (document) {
      loadConversations()
    }
  }, [document])

  const loadConversations = async () => {
    if (!document) return
    
    setLoading(true)
    try {
      const data = await chatAPI.getConversations(document.id)
      setConversations(data)
    } catch (error) {
      console.error('Error loading conversations:', error)
    } finally {
      setLoading(false)
    }
  }

  const formatDate = (dateString) => {
    const date = new Date(dateString)
    const now = new Date()
    const diffTime = Math.abs(now - date)
    const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24))
    
    if (diffDays === 0) {
      return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    } else if (diffDays === 1) {
      return 'Yesterday'
    } else if (diffDays < 7) {
      return date.toLocaleDateString([], { weekday: 'short' })
    } else {
      return date.toLocaleDateString([], { month: 'short', day: 'numeric' })
    }
  }

  const getPreview = (conversation) => {
    if (conversation.messages && conversation.messages.length > 0) {
      const lastMessage = conversation.messages[conversation.messages.length - 1]
      const preview = lastMessage.content.substring(0, 60)
      return preview + (lastMessage.content.length > 60 ? '...' : '')
    }
    return 'No messages'
  }

  if (!document) return null

  return (
    <div className="conversation-history">
      <div className="conversation-history-header">
        <h4>Conversations</h4>
        <button onClick={loadConversations} className="refresh-button" title="Refresh">
          ↻
        </button>
      </div>
      
      {loading ? (
        <div className="loading-state">Loading...</div>
      ) : conversations.length === 0 ? (
        <div className="empty-conversations">
          <p>No conversations yet</p>
          <p className="hint">Start asking questions to create conversations</p>
        </div>
      ) : (
        <div className="conversation-list">
          {conversations.map((conv) => (
            <div
              key={conv.id}
              className={`conversation-item ${selectedConversationId === conv.id ? 'selected' : ''}`}
              onClick={() => onSelectConversation(conv.id)}
            >
              <div className="conversation-preview">
                {getPreview(conv)}
              </div>
              <div className="conversation-meta">
                <span className="conversation-date">{formatDate(conv.created_at)}</span>
                <span className="message-count">
                  {conv.messages?.length || 0} messages
                </span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default ConversationHistory

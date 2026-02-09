import React, { useState, useEffect, useRef } from 'react'
import { chatAPI } from '../services/api'
import './ChatInterface.css'

const ChatInterface = ({ document, conversationId, onConversationChange }) => {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [summarizing, setSummarizing] = useState(false)
  const [currentConversationId, setCurrentConversationId] = useState(conversationId)
  const messagesEndRef = useRef(null)

  useEffect(() => {
    setCurrentConversationId(conversationId)
    if (conversationId) {
      loadConversation(conversationId)
    } else {
      setMessages([])
    }
  }, [conversationId, document])

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const loadConversation = async (convId) => {
    try {
      const conversation = await chatAPI.getConversation(convId)
      setMessages(conversation.messages || [])
      setCurrentConversationId(convId)
      if (onConversationChange) {
        onConversationChange(convId)
      }
    } catch (error) {
      console.error('Error loading conversation:', error)
    }
  }

  const handleAsk = async (e) => {
    e.preventDefault()
    if (!input.trim() || loading) return

    const question = input.trim()
    setInput('')
    setLoading(true)

    // Add user message immediately
    const userMessage = { role: 'user', content: question, timestamp: new Date() }
    setMessages(prev => [...prev, userMessage])

    try {
      const response = await chatAPI.ask(document.id, question, currentConversationId)
      
      // Add assistant response
      const assistantMessage = { role: 'assistant', content: response.answer, timestamp: new Date() }
      setMessages(prev => [...prev, assistantMessage])

      // Update conversation ID if it's a new conversation
      if (response.conversation_id !== currentConversationId) {
        setCurrentConversationId(response.conversation_id)
        if (onConversationChange) {
          onConversationChange(response.conversation_id)
        }
      }
    } catch (error) {
      console.error('Error asking question:', error)
      const errorMessage = {
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please make sure Ollama is running and try again.',
        timestamp: new Date(),
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setLoading(false)
    }
  }

  const handleSummarize = async () => {
    if (summarizing) return

    setSummarizing(true)
    try {
      const response = await chatAPI.summarize(document.id)
      
      // Create new conversation view with summary
      setMessages([
        { role: 'assistant', content: `Summary:\n\n${response.summary}`, timestamp: new Date() }
      ])
      setCurrentConversationId(response.conversation_id)
      if (onConversationChange) {
        onConversationChange(response.conversation_id)
      }
    } catch (error) {
      console.error('Error generating summary:', error)
      alert('Failed to generate summary. Please make sure Ollama is running.')
    } finally {
      setSummarizing(false)
    }
  }

  const formatTime = (timestamp) => {
    if (!timestamp) return ''
    const date = new Date(timestamp)
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  }

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <div className="chat-document-info">
          <h3>{document.filename}</h3>
          <span className="document-type-badge">{document.file_type.toUpperCase()}</span>
        </div>
        <button
          className="summarize-button"
          onClick={handleSummarize}
          disabled={summarizing}
        >
          {summarizing ? 'Generating...' : 'Generate Summary'}
        </button>
      </div>

      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="empty-chat">
            <p>Start a conversation by asking a question about this document.</p>
            <p className="hint">Or click "Generate Summary" to get an overview.</p>
          </div>
        ) : (
          messages.map((message, index) => (
            <div key={index} className={`message ${message.role}`}>
              <div className="message-content">
                <div className="message-text">{message.content}</div>
                <div className="message-time">{formatTime(message.timestamp)}</div>
              </div>
            </div>
          ))
        )}
        {loading && (
          <div className="message assistant">
            <div className="message-content">
              <div className="message-text">
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form className="chat-input-form" onSubmit={handleAsk}>
        <input
          type="text"
          className="chat-input"
          placeholder="Ask a question about this document..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={loading}
        />
        <button
          type="submit"
          className="send-button"
          disabled={loading || !input.trim()}
        >
          Send
        </button>
      </form>
    </div>
  )
}

export default ChatInterface

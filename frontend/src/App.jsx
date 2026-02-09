import React, { useState, useEffect } from 'react'
import FileUpload from './components/FileUpload'
import DocumentList from './components/DocumentList'
import ChatInterface from './components/ChatInterface'
import ConversationHistory from './components/ConversationHistory'
import './App.css'

function App() {
  const [documents, setDocuments] = useState([])
  const [selectedDocument, setSelectedDocument] = useState(null)
  const [conversationId, setConversationId] = useState(null)

  useEffect(() => {
    fetchDocuments()
  }, [])

  const fetchDocuments = async () => {
    try {
      const response = await fetch('/api/documents/')
      if (response.ok) {
        const data = await response.json()
        setDocuments(data)
      }
    } catch (error) {
      console.error('Error fetching documents:', error)
    }
  }

  const handleDocumentUpload = () => {
    fetchDocuments()
  }

  const handleDocumentSelect = (document) => {
    setSelectedDocument(document)
    setConversationId(null) // Reset conversation when selecting new document
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>Document Analyzer</h1>
        <p>Upload documents and ask questions using AI</p>
      </header>
      
      <div className="app-container">
        <div className="sidebar">
          <FileUpload onUpload={handleDocumentUpload} />
          <DocumentList 
            documents={documents}
            selectedDocument={selectedDocument}
            onSelect={handleDocumentSelect}
            onDelete={fetchDocuments}
          />
          {selectedDocument && (
            <ConversationHistory
              document={selectedDocument}
              selectedConversationId={conversationId}
              onSelectConversation={setConversationId}
            />
          )}
        </div>
        
        <div className="main-content">
          {selectedDocument ? (
            <ChatInterface
              document={selectedDocument}
              conversationId={conversationId}
              onConversationChange={setConversationId}
            />
          ) : (
            <div className="welcome-message">
              <h2>Welcome to Document Analyzer</h2>
              <p>Upload a document to get started. Supported formats:</p>
              <ul>
                <li>PDF (.pdf)</li>
                <li>Text (.txt)</li>
                <li>Word (.docx)</li>
                <li>Excel (.xlsx)</li>
              </ul>
              <p>Once uploaded, select a document to ask questions or get summaries.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default App

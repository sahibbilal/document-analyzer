import React, { useState } from 'react'
import { documentAPI } from '../services/api'
import './DocumentList.css'

const DocumentList = ({ documents, selectedDocument, onSelect, onDelete }) => {
  const [deleting, setDeleting] = useState(null)

  const handleDelete = async (e, documentId) => {
    e.stopPropagation()
    if (!window.confirm('Are you sure you want to delete this document?')) {
      return
    }

    setDeleting(documentId)
    try {
      await documentAPI.delete(documentId)
      if (onDelete) {
        onDelete()
      }
    } catch (error) {
      console.error('Error deleting document:', error)
      alert('Failed to delete document')
    } finally {
      setDeleting(null)
    }
  }

  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  }

  const getFileIcon = (fileType) => {
    switch (fileType) {
      case 'pdf':
        return '📕'
      case 'docx':
        return '📘'
      case 'xlsx':
        return '📊'
      case 'txt':
        return '📄'
      default:
        return '📄'
    }
  }

  if (documents.length === 0) {
    return (
      <div className="document-list-container">
        <h3>Documents</h3>
        <div className="empty-state">
          <p>No documents uploaded yet</p>
        </div>
      </div>
    )
  }

  return (
    <div className="document-list-container">
      <h3>Documents ({documents.length})</h3>
      <div className="document-list">
        {documents.map((doc) => (
          <div
            key={doc.id}
            className={`document-item ${selectedDocument?.id === doc.id ? 'selected' : ''}`}
            onClick={() => onSelect(doc)}
          >
            <div className="document-icon">{getFileIcon(doc.file_type)}</div>
            <div className="document-info">
              <div className="document-name">{doc.filename}</div>
              <div className="document-meta">
                <span className="document-type">{doc.file_type.toUpperCase()}</span>
                <span className="document-date">{formatDate(doc.upload_date)}</span>
              </div>
            </div>
            <button
              className="delete-button"
              onClick={(e) => handleDelete(e, doc.id)}
              disabled={deleting === doc.id}
              title="Delete document"
            >
              {deleting === doc.id ? '...' : '×'}
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}

export default DocumentList

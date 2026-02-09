import React, { useCallback, useState } from 'react'
import { useDropzone } from 'react-dropzone'
import { documentAPI } from '../services/api'
import './FileUpload.css'

const FileUpload = ({ onUpload }) => {
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState(null)
  const [success, setSuccess] = useState(false)

  const onDrop = useCallback(async (acceptedFiles) => {
    if (acceptedFiles.length === 0) return

    const file = acceptedFiles[0]
    setUploading(true)
    setError(null)
    setSuccess(false)

    try {
      console.log('Uploading file:', file.name, 'Size:', file.size, 'bytes')
      const result = await documentAPI.upload(file)
      console.log('Upload successful:', result)
      setSuccess(true)
      if (onUpload) {
        onUpload()
      }
      setTimeout(() => setSuccess(false), 3000)
    } catch (err) {
      console.error('Upload error:', err)
      const errorMessage = err.response?.data?.detail || err.message || 'Upload failed'
      setError(errorMessage)
      console.error('Error details:', errorMessage)
    } finally {
      setUploading(false)
    }
  }, [onUpload])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'text/plain': ['.txt'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
    },
    maxFiles: 1,
    disabled: uploading,
  })

  return (
    <div className="file-upload-container">
      <div
        {...getRootProps()}
        className={`file-upload-dropzone ${isDragActive ? 'active' : ''} ${uploading ? 'uploading' : ''}`}
      >
        <input {...getInputProps()} />
        <div className="file-upload-content">
          {uploading ? (
            <div className="upload-status">
              <div className="spinner"></div>
              <p>Uploading...</p>
            </div>
          ) : (
            <>
              <div className="upload-icon">📄</div>
              <p className="upload-text">
                {isDragActive
                  ? 'Drop the file here'
                  : 'Drag & drop a file here, or click to select'}
              </p>
              <p className="upload-hint">
                PDF, TXT, DOCX, or XLSX
              </p>
            </>
          )}
        </div>
      </div>
      
      {error && (
        <div className="upload-message error">
          {error}
        </div>
      )}
      
      {success && (
        <div className="upload-message success">
          File uploaded successfully!
        </div>
      )}
    </div>
  )
}

export default FileUpload

import React from 'react'

export default function ImageUploader({ onUpload }) {
  const handleFileChange = (e) => {
    try {
      const file = e.target.files[0]
      if (!file) return
      
      // Validate file type
      if (!file.type.startsWith('image/')) {
        console.error('Please select a valid image file')
        return
      }
      
      onUpload(file)
    } catch (error) {
      console.error('Error handling file upload:', error)
    }
  }
  return (
    <div>
      <input type="file" accept="image/*" onChange={handleFileChange} />
    </div>
  )
}

/**
 * LinkedIn PDF uploader component
 */

import { useState } from "react";

export function PdfUploader({ onUpload, loading }) {
  const [fileName, setFileName] = useState("");

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        const base64 = event.target.result.split(",")[1];
        setFileName(file.name);
        onUpload(base64);
      };
      reader.readAsDataURL(file);
    }
  };

  return (
    <div className="pdf-uploader">
      <label htmlFor="pdf-input" className="upload-label">
        📄 Upload LinkedIn PDF
      </label>
      <input
        id="pdf-input"
        type="file"
        accept=".pdf"
        onChange={handleFileChange}
        disabled={loading}
        className="file-input"
      />
      {fileName && <p className="file-name">Selected: {fileName}</p>}
    </div>
  );
}

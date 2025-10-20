import React, { useState } from "react";
import axios from "axios";

function App() {
  const [summary, setSummary] = useState("");
  const [prompt, setPrompt] = useState("");
  const [generatedImage, setGeneratedImage] = useState(null);
  const [loadingSummary, setLoadingSummary] = useState(false);
  const [loadingGenerate, setLoadingGenerate] = useState(false);

  const handleImageUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const formData = new FormData();
    formData.append("file", file);

    setLoadingSummary(true);
    setSummary("");
    try {
      const res = await axios.post("http://localhost:8000/image/summarize", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      if (res.data.summary) setSummary(res.data.summary);
      else if (res.data.error) setSummary("Error: " + res.data.error);
    } catch (err) {
      console.error(err);
      setSummary("Network or server error while summarizing image.");
    } finally {
      setLoadingSummary(false);
    }
  };

  const handleTextToImage = async () => {
    if (!prompt || prompt.trim().length === 0) {
      alert("Please enter a prompt.");
      return;
    }
    setLoadingGenerate(true);
    setGeneratedImage(null);
    try {
      const formData = new FormData();
      formData.append("prompt", prompt);
      const res = await axios.post("http://localhost:8000/text-to-image", formData);
      if (res.data.image_url) {
        setGeneratedImage(res.data.image_url);
      } else if (res.data.error) {
        alert("Server error: " + res.data.error);
      }
    } catch (err) {
      console.error(err);
      alert("Network or server error while generating image.");
    } finally {
      setLoadingGenerate(false);
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>AI Visual Intelligence Platform</h1>

      <section style={{ marginTop: 20 }}>
        <h3>Image summarization</h3>
        <input type="file" accept="image/*" onChange={handleImageUpload} />
        <div style={{ marginTop: 10 }}>
          {loadingSummary ? <em>Analyzing image...</em> : summary ? <b>Summary:</b> : null}
          {summary && <div style={{ marginTop: 6 }}>{summary}</div>}
        </div>
      </section>

      <section style={{ marginTop: 30 }}>
        <h3>Text to image</h3>
        <input
          type="text"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="Describe an image..."
          style={{ width: 400, padding: 6 }}
        />
        <button onClick={handleTextToImage} style={{ marginLeft: 8, padding: "6px 12px" }}>
          {loadingGenerate ? "Generating..." : "Generate"}
        </button>

        <div style={{ marginTop: 20 }}>
          {generatedImage && (
            <div>
              <h4>Generated image</h4>
              <img
                src={`http://localhost:8000/${generatedImage}`}
                alt="Generated"
                style={{ maxWidth: "90%", height: "auto", border: "1px solid #ddd" }}
              />
            </div>
          )}
        </div>
      </section>
    </div>
  );
}

export default App;

/**
 * Input bar component for taking user input
 */

import { useState } from "react";

export function InputBar({ onAnalyze, loading }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim()) {
      onAnalyze(input);
    }
  };

  return (
    <div className="input-container">
      <form onSubmit={handleSubmit} className="input-form">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Enter GitHub/LeetCode/LinkedIn profile link or username..."
          className="input-field"
          disabled={loading}
        />
        <button
          type="submit"
          className="analyze-button"
          disabled={loading || !input.trim()}
        >
          {loading ? "Analyzing..." : "Analyze Profile"}
        </button>
      </form>
    </div>
  );
}

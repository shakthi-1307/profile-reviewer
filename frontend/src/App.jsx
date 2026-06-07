/**
 * Main Application Component
 */

import { useState } from "react";
import "./App.css";
import { InputBar } from "./components/InputBar";
import { Loader } from "./components/Loader";
import { ErrorCard } from "./components/ErrorCard";
import { GitHubView } from "./components/github/GitHubView";
import { LeetCodeView } from "./components/leetcode/LeetCodeView";
import { LinkedInView } from "./components/linkedin/LinkedInView";
import { PdfUploader } from "./components/linkedin/PdfUploader";
import { useAnalyze } from "./hooks/useAnalyze";
import { platformConfig } from "./constants/platforms";

function App() {
  const { data, loading, error, platform, analyze, reset } = useAnalyze();

  const handleAnalyze = async (input) => {
    await analyze(input);
  };

  const handleLinkedInPdfUpload = async (base64) => {
    // TODO: Implement LinkedIn PDF analysis when backend is ready
    console.log("LinkedIn PDF upload not yet implemented");
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="app-header">
        <div className="header-content">
          <h1>🔍 Profile Reviewer</h1>
          <p>Analyze GitHub, LeetCode, and LinkedIn profiles with AI insights</p>
        </div>
      </header>

      {/* Main Content */}
      <main className="app-main">
        {!data && !loading && !error && (
          <div className="welcome-section">
            <InputBar onAnalyze={handleAnalyze} loading={loading} />
            <div className="welcome-info">
              <p>Enter any GitHub username, LeetCode handle, or LinkedIn profile link to get started</p>
            </div>
          </div>
        )}

        {loading && <Loader />}

        {error && (
          <ErrorCard
            error={error}
            onRetry={() => {
              reset();
              document.querySelector(".input-field")?.focus();
            }}
          />
        )}

        {data && (
          <div
            className="results-container"
            style={{
              borderTop: `4px solid ${platformConfig[data.platform]?.color || "#000"}`,
            }}
          >
            <div className="results-header">
              <h2>{platformConfig[data.platform]?.name || "Profile"}</h2>
              <button onClick={reset} className="new-analysis-button">
                ← New Analysis
              </button>
            </div>

            {data.platform === "github" && <GitHubView data={data} />}
            {data.platform === "leetcode" && <LeetCodeView data={data} />}
            {data.platform === "linkedin" && <LinkedInView data={data} />}
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="app-footer">
        <p>
          Built with React + FastAPI + Claude AI • Analyzing profiles to help you understand your
          strengths
        </p>
      </footer>
    </div>
  );
}

export default App;

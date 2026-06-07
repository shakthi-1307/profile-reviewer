/**
 * Custom hook for profile analysis
 * Manages loading, error states, and API calls
 */

import { useState } from "react";
import { apiClient } from "../api/client";
import { detectPlatform, extractUsername } from "../utils/detectPlatform";

export function useAnalyze() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [platform, setPlatform] = useState(null);

  const analyze = async (input) => {
    try {
      setLoading(true);
      setError(null);

      const detectedPlatform = detectPlatform(input);
      if (detectedPlatform === "unknown") {
        throw new Error("Please enter a valid GitHub, LeetCode, or LinkedIn profile");
      }

      const username = extractUsername(input, detectedPlatform);
      if (!username) {
        throw new Error("Could not extract username from input");
      }

      setPlatform(detectedPlatform);

      let result;
      if (detectedPlatform === "github") {
        result = await apiClient.analyzeGitHub(username);
      } else if (detectedPlatform === "leetcode") {
        result = await apiClient.analyzeLeetCode(username);
      } else if (detectedPlatform === "linkedin") {
        // For LinkedIn, would need PDF upload
        throw new Error("LinkedIn analysis requires PDF upload");
      }

      setData(result);
    } catch (err) {
      setError(err.message);
      setData(null);
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setData(null);
    setError(null);
    setLoading(false);
    setPlatform(null);
  };

  return { data, loading, error, platform, analyze, reset };
}

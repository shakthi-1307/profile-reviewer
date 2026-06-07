/**
 * Centralized API client for all backend calls
 * All API requests go through this file
 */

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const apiClient = {
  /**
   * Analyzes a GitHub profile
   */
  async analyzeGitHub(username) {
    const response = await fetch(`${API_URL}/analyze/github`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username }),
    });

    if (!response.ok) {
      throw new Error(`GitHub analysis failed: ${response.statusText}`);
    }

    return response.json();
  },

  /**
   * Analyzes a LeetCode profile
   */
  async analyzeLeetCode(username) {
    const response = await fetch(`${API_URL}/analyze/leetcode`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username }),
    });

    if (!response.ok) {
      throw new Error(`LeetCode analysis failed: ${response.statusText}`);
    }

    return response.json();
  },

  /**
   * Analyzes a LinkedIn profile (requires PDF)
   */
  async analyzeLinkedIn(pdfBase64) {
    const response = await fetch(`${API_URL}/analyze/linkedin`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ profile_data: pdfBase64 }),
    });

    if (!response.ok) {
      throw new Error(`LinkedIn analysis failed: ${response.statusText}`);
    }

    return response.json();
  },
};

/**
 * Platform detection utilities
 */

export function detectPlatform(input) {
  const lower = input.toLowerCase();

  if (lower.includes("github")) {
    return "github";
  } else if (lower.includes("leetcode")) {
    return "leetcode";
  } else if (lower.includes("linkedin")) {
    return "linkedin";
  }

  return "unknown";
}

export function extractUsername(input, platform) {
  // Remove URL prefixes
  let cleaned = input
    .replace("https://", "")
    .replace("http://", "")
    .replace("www.", "");

  // Remove trailing slash
  cleaned = cleaned.replace(/\/$/, "");

  if (platform === "github") {
    if (cleaned.includes("github.com/")) {
      return cleaned.split("github.com/")[1].split("/")[0];
    }
  } else if (platform === "leetcode") {
    if (cleaned.includes("leetcode.com/")) {
      const parts = cleaned.split("leetcode.com/")[1].split("/");
      return parts[parts.length - 1] || parts[0];
    }
  } else if (platform === "linkedin") {
    if (cleaned.includes("linkedin.com/")) {
      const parts = cleaned.split("linkedin.com/")[1].split("/");
      return parts[parts.length - 1] || parts[0];
    }
  }

  return cleaned.split("/")[0];
}

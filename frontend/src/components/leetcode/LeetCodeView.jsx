/**
 * Main LeetCode profile view component
 */

import { StatCard } from "../shared/StatCard";
import { StrengthPanel } from "../shared/StrengthPanel";
import { WeakPanel } from "../shared/WeakPanel";
import { ProblemStats } from "./ProblemStats";
import { BadgeRow } from "./BadgeRow";

export function LeetCodeView({ data }) {
  if (!data) return null;

  const { user, problem_stats, badges, days_active, analysis } = data;

  return (
    <div className="profile-view leetcode-view">
      {/* Profile Header */}
      <div className="profile-header">
        {user.avatar_url && <img src={user.avatar_url} alt={user.username} className="profile-avatar" />}
        <div className="profile-info">
          <h1>{user.real_name || user.username}</h1>
          <p className="profile-username">@{user.username}</p>
          {user.bio && <p className="profile-bio">{user.bio}</p>}
          {user.location && <p className="profile-location">📍 {user.location}</p>}
        </div>
      </div>

      {/* Analysis Section */}
      {analysis && (
        <div className="analysis-section">
          <h2>AI Analysis</h2>
          <div className="analysis-grid">
            <div className="analysis-card">
              <h3>Summary</h3>
              <p>{analysis.summary}</p>
            </div>
            <div className="analysis-card">
              <h3>Skill Level</h3>
              <p className="skill-badge">{analysis.skill_level}</p>
            </div>
            <div className="analysis-card">
              <h3>Consistency</h3>
              <p>{analysis.consistency}</p>
            </div>
            <div className="analysis-card full-width">
              <h3>Recruiter Verdict</h3>
              <p>{analysis.recruiter_verdict}</p>
            </div>
          </div>
          <div className="panels-row">
            <StrengthPanel strengths={analysis.strong_sides} />
            <WeakPanel weaknesses={analysis.weak_sides} />
          </div>
        </div>
      )}

      {/* Stats */}
      <div className="stats-grid">
        <StatCard label="Ranking" value={user.ranking} icon="🏆" />
        <StatCard label="Reputation" value={user.reputation} icon="⭐" />
        <StatCard label="Days Active" value={days_active} icon="📅" />
      </div>

      {/* Problem Statistics */}
      <ProblemStats stats={problem_stats} />

      {/* Badges */}
      <BadgeRow badges={badges} />
    </div>
  );
}

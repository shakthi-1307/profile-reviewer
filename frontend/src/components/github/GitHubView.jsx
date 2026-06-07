/**
 * Main GitHub profile view component
 */

import { StatCard } from "../shared/StatCard";
import { StrengthPanel } from "../shared/StrengthPanel";
import { WeakPanel } from "../shared/WeakPanel";
import { RepoCard } from "./RepoCard";
import { LangChart } from "./LangChart";
import { ActivityBar } from "./ActivityBar";

export function GitHubView({ data }) {
  if (!data) return null;

  const { user, repositories, primary_languages, days_active, total_days, contribution_days, total_stars, total_forks, analysis } =
    data;

  return (
    <div className="profile-view github-view">
      {/* Profile Header */}
      <div className="profile-header">
        <img src={user.avatar_url} alt={user.name} className="profile-avatar" />
        <div className="profile-info">
          <div className="name-badges-row">
            <h1>{user.name}</h1>
            <div className="badges-row-horizontal">
              <span className="badge-platform">GitHub</span>
              <span className="badge-level">Expert</span>
            </div>
          </div>
          <p className="profile-username">@{data.username}</p>
          {user.bio && <p className="profile-bio">{user.bio}</p>}
          <div className="profile-meta">
            {user.location && <p className="profile-location">📍 {user.location}</p>}
            {user.company && <p className="profile-company">🏢 {user.company}</p>}
          </div>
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
              <h3>Experience Level</h3>
              <p className="experience-badge">{analysis.experience_level}</p>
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

      {/* Stats Grid */}
      <div className="stats-grid">
        <StatCard label="Followers" value={user.followers} icon="👥" />
        <StatCard label="Following" value={user.following} icon="🔗" />
        <StatCard label="Public Repos" value={user.public_repos} icon="📦" />
        <StatCard label="Total Stars" value={total_stars} icon="⭐" />
        <StatCard label="Total Forks" value={total_forks} icon="🍴" />
      </div>

      {/* Language Chart */}
      <LangChart languages={primary_languages} />

      {/* Activity */}
      <ActivityBar daysActive={days_active} totalDays={total_days} contributionDays={contribution_days} />

      {/* Repositories */}
      <div className="repositories-section">
        <h2>Top Repositories</h2>
        <div className="repos-grid">
          {repositories.map((repo) => (
            <RepoCard key={repo.name} repo={repo} />
          ))}
        </div>
      </div>
    </div>
  );
}

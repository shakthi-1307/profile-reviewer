/**
 * LeetCode problem statistics display
 */

import { StatCard } from "../shared/StatCard";

export function ProblemStats({ stats }) {
  return (
    <div className="problem-stats">
      <h3>Problem Statistics</h3>
      <div className="stats-grid">
        <div className="stat-item easy">
          <p className="stat-label">Easy</p>
          <p className="stat-value">{stats.total_easy}</p>
        </div>
        <div className="stat-item medium">
          <p className="stat-label">Medium</p>
          <p className="stat-value">{stats.total_medium}</p>
        </div>
        <div className="stat-item hard">
          <p className="stat-label">Hard</p>
          <p className="stat-value">{stats.total_hard}</p>
        </div>
        <div className="stat-item total">
          <p className="stat-label">Total Solved</p>
          <p className="stat-value">{stats.total_solved}</p>
        </div>
      </div>
    </div>
  );
}

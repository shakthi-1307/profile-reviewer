/**
 * GitHub repository card component
 * Displays individual repository details
 */

import { Badge } from "../shared/Badge";
import { shortenNumber } from "../../utils/formatters";

export function RepoCard({ repo }) {
  return (
    <a href={repo.url} target="_blank" rel="noopener noreferrer" className="repo-card">
      <div className="repo-header">
        <h4>{repo.name}</h4>
        <div className="repo-stats">
          <span className="stat">⭐ {shortenNumber(repo.stars)}</span>
          <span className="stat">🍴 {shortenNumber(repo.forks)}</span>
        </div>
      </div>
      {repo.description && <p className="repo-description">{repo.description}</p>}
      <div className="repo-footer">
        {repo.language && <Badge text={repo.language} variant="primary" />}
        {repo.topics &&
          repo.topics.slice(0, 3).map((topic) => (
            <Badge key={topic} text={topic} variant="secondary" />
          ))}
      </div>
    </a>
  );
}

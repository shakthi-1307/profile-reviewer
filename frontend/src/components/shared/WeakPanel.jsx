/**
 * Weak sides panel component
 * Displays areas for improvement
 */

export function WeakPanel({ weaknesses, title = "Weak Sides" }) {
  if (!weaknesses || weaknesses.length === 0) {
    return null;
  }

  return (
    <div className="panel weak-panel">
      <h3>⚠️ {title}</h3>
      <div className="weaknesses-list">
        {weaknesses.map((weakness, idx) => (
          <div key={idx} className="weakness-item">
            <span className="warning-icon">•</span>
            <p>{weakness}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

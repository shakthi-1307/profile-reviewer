/**
 * GitHub language breakdown chart
 */

export function LangChart({ languages }) {
  if (!languages || Object.keys(languages).length === 0) {
    return null;
  }

  const total = Object.values(languages).reduce((a, b) => a + b, 0);
  const entries = Object.entries(languages);

  return (
    <div className="lang-chart">
      <h3>Language Breakdown</h3>
      <div className="lang-bars">
        {entries.map(([lang, count]) => (
          <div key={lang} className="lang-bar-item">
            <div className="lang-bar">
              <div
                className="lang-bar-fill"
                style={{ width: `${(count / total) * 100}%` }}
              ></div>
            </div>
            <span className="lang-label">
              {lang} ({Math.round((count / total) * 100)}%)
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}

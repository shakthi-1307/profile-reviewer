/**
 * Error display component
 */

export function ErrorCard({ error, onRetry }) {
  return (
    <div className="error-card">
      <div className="error-header">
        <span className="error-icon">⚠️</span>
        <h2>Analysis Failed</h2>
      </div>
      <p className="error-message">{error}</p>
      {onRetry && (
        <button onClick={onRetry} className="retry-button">
          Try Again
        </button>
      )}
    </div>
  );
}

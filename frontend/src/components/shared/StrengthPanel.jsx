/**
 * Strong sides panel component
 * Displays positive attributes
 */

export function StrengthPanel({ strengths, title = "Strong Sides" }) {
  if (!strengths || strengths.length === 0) {
    return null;
  }

  return (
    <div className="panel strength-panel">
      <h3>💪 {title}</h3>
      <div className="strengths-list">
        {strengths.map((strength, idx) => (
          <div key={idx} className="strength-item">
            <span className="checkmark">✓</span>
            <p>{strength}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

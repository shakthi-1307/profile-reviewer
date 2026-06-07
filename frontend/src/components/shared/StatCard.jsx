/**
 * Stat card component - reusable for displaying single metrics
 */

import { shortenNumber } from "../../utils/formatters";

export function StatCard({ label, value, icon = "" }) {
  return (
    <div className="stat-card">
      {icon && <span className="stat-icon">{icon}</span>}
      <div className="stat-content">
        <p className="stat-label">{label}</p>
        <p className="stat-value">{typeof value === "number" ? shortenNumber(value) : value}</p>
      </div>
    </div>
  );
}

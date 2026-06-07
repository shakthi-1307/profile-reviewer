/**
 * LeetCode badges display
 */

import { Badge } from "../shared/Badge";

export function BadgeRow({ badges }) {
  if (!badges || badges.length === 0) {
    return null;
  }

  return (
    <div className="badge-row">
      <h3>Badges & Achievements</h3>
      <div className="badges-container">
        {badges.map((badge) => (
          <Badge key={badge} text={badge} variant="primary" />
        ))}
      </div>
    </div>
  );
}

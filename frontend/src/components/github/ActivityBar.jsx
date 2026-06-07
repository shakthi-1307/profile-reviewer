/**
 * GitHub activity indicator component
 */

export function ActivityBar({ daysActive, totalDays, contributionDays }) {
  const getActivityLevel = (contribution, total) => {
    if (!contribution || !total) return "Unable to determine";
    
    const percentage = (contribution / total) * 100;
    
    if (percentage < 10) return "Low activity";
    if (percentage < 25) return "Moderate activity";
    if (percentage < 50) return "Regular contributor";
    if (percentage < 75) return "Very active contributor";
    return "Extremely active contributor";
  };

  return (
    <div className="activity-bar">
      <h3>Activity</h3>
      <div className="activity-content">
        <p className="activity-days">{daysActive}</p>
        <p className="activity-status">
          {getActivityLevel(contributionDays, totalDays)}
        </p>
      </div>
    </div>
  );
}

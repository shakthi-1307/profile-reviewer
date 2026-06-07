/**
 * Loading indicator component
 */

export function Loader() {
  return (
    <div className="loader-container">
      <div className="loader-spinner"></div>
      <p>Fetching profile and analyzing with Claude AI...</p>
    </div>
  );
}

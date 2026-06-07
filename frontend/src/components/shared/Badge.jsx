/**
 * Badge component for displaying tags, languages, skills, etc.
 */

export function Badge({ text, variant = "default" }) {
  return <span className={`badge badge-${variant}`}>{text}</span>;
}

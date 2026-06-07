/**
 * Main LinkedIn profile view component
 */

import { StatCard } from "../shared/StatCard";
import { StrengthPanel } from "../shared/StrengthPanel";
import { WeakPanel } from "../shared/WeakPanel";
import { Badge } from "../shared/Badge";

export function LinkedInView({ data }) {
  if (!data) return null;

  const { user, experience, education, skills, certifications, analysis } = data;

  return (
    <div className="profile-view linkedin-view">
      {/* Profile Header */}
      <div className="profile-header">
        {user.profile_picture_url && (
          <img src={user.profile_picture_url} alt={user.name} className="profile-avatar" />
        )}
        <div className="profile-info">
          <h1>{user.name}</h1>
          {user.headline && <p className="profile-headline">{user.headline}</p>}
          {user.bio && <p className="profile-bio">{user.bio}</p>}
          {user.location && <p className="profile-location">📍 {user.location}</p>}
          {user.connections && <p className="profile-connections">👥 {user.connections} connections</p>}
        </div>
      </div>

      {/* Analysis Section */}
      {analysis && (
        <div className="analysis-section">
          <h2>AI Analysis</h2>
          <div className="analysis-grid">
            <div className="analysis-card">
              <h3>Summary</h3>
              <p>{analysis.summary}</p>
            </div>
            <div className="analysis-card">
              <h3>Career Trajectory</h3>
              <p>{analysis.career_trajectory}</p>
            </div>
            <div className="analysis-card full-width">
              <h3>Recruiter Verdict</h3>
              <p>{analysis.recruiter_verdict}</p>
            </div>
          </div>
          <div className="panels-row">
            <StrengthPanel strengths={analysis.strong_sides} />
            <WeakPanel weaknesses={analysis.weak_sides} />
          </div>
        </div>
      )}

      {/* Skills */}
      {skills && skills.length > 0 && (
        <div className="skills-section">
          <h2>Skills</h2>
          <div className="badges-container">
            {skills.map((skill) => (
              <Badge key={skill} text={skill} variant="primary" />
            ))}
          </div>
        </div>
      )}

      {/* Experience */}
      {experience && experience.length > 0 && (
        <div className="experience-section">
          <h2>Experience</h2>
          <div className="experience-list">
            {experience.map((exp, idx) => (
              <div key={idx} className="experience-item">
                <h3>{exp.title}</h3>
                <p className="company">{exp.company}</p>
                <p className="duration">{exp.duration}</p>
                {exp.description && <p className="description">{exp.description}</p>}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Education */}
      {education && education.length > 0 && (
        <div className="education-section">
          <h2>Education</h2>
          <div className="education-list">
            {education.map((edu, idx) => (
              <div key={idx} className="education-item">
                <h3>{edu.degree}</h3>
                <p className="institution">{edu.institution}</p>
                <p className="field">{edu.field}</p>
                {edu.graduation_date && <p className="date">{edu.graduation_date}</p>}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Certifications */}
      {certifications && certifications.length > 0 && (
        <div className="certifications-section">
          <h2>Certifications</h2>
          <div className="badges-container">
            {certifications.map((cert) => (
              <Badge key={cert} text={cert} variant="secondary" />
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

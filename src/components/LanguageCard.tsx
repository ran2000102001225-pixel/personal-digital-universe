import { useState } from 'react';
import { Language } from '../types';

interface LanguageCardProps {
  language: Language;
}

export function LanguageCard({ language }: LanguageCardProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  return (
    <div className="language-card" onClick={() => setIsExpanded(!isExpanded)}>
      <div className="language-header">
        <span className="flag">{language.flag}</span>
        <div className="language-info">
          <h3>{language.name}</h3>
          <p>{language.description}</p>
        </div>
        <span className="expand-icon">{isExpanded ? '▼' : '▲'}</span>
      </div>

      {isExpanded && (
        <div className="language-content">
          <div className="resources">
            <h4>📚 学习资源</h4>
            <div className="resource-list">
              {language.resources.map(resource => (
                <a
                  key={resource.id}
                  href={resource.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="resource-item"
                >
                  <img
                    src={resource.image}
                    alt={resource.title}
                    loading="lazy"
                  />
                  <div className="resource-info">
                    <h5>{resource.title}</h5>
                    <p>{resource.description}</p>
                  </div>
                </a>
              ))}
            </div>
          </div>

          <div className="tips">
            <h4>💡 学习小贴士</h4>
            <ul>
              {language.tips.map((tip, index) => (
                <li key={index}>• {tip}</li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
}

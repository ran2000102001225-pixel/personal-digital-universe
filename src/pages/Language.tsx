import { LanguageCard } from '../components/LanguageCard';
import data from '../data/data.json';

export function Language() {
  return (
    <div className="language-page">
      <header className="page-header">
        <h1>🌍 语言学习</h1>
        <p>探索不同语言的魅力，开启你的多语言之旅</p>
      </header>

      <div className="language-list">
        {data.languages.map(language => (
          <LanguageCard key={language.id} language={language} />
        ))}
      </div>

      <div className="learning-tips">
        <h2>💡 语言学习小贴士</h2>
        <div className="tips-grid">
          {data.learningTips.map(tip => (
            <div key={tip.id} className="tip-card">
              <h4>{tip.title}</h4>
              <p>{tip.content}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

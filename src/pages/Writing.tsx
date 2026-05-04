import { useState } from 'react';
import { ToolCard } from '../components/ToolCard';
import data from '../data/data.json';

export function Writing() {
  const [viewMode, setViewMode] = useState<'card' | 'list'>('card');
  const [activeTab, setActiveTab] = useState<'tools' | 'platforms' | 'skills' | 'ebooks'>('tools');

  return (
    <div className="writing-page">
      <header className="page-header">
        <h1>✍️ 写作天地</h1>
        <p>发现优质写作工具，提升你的写作技能</p>
      </header>

      <div className="tabs">
        <button
          className={`tab-btn ${activeTab === 'tools' ? 'active' : ''}`}
          onClick={() => setActiveTab('tools')}
        >
          🛠️ 写作工具
        </button>
        <button
          className={`tab-btn ${activeTab === 'platforms' ? 'active' : ''}`}
          onClick={() => setActiveTab('platforms')}
        >
          🌐 发布平台
        </button>
        <button
          className={`tab-btn ${activeTab === 'skills' ? 'active' : ''}`}
          onClick={() => setActiveTab('skills')}
        >
          💡 写作技巧
        </button>
        <button
          className={`tab-btn ${activeTab === 'ebooks' ? 'active' : ''}`}
          onClick={() => setActiveTab('ebooks')}
        >
          📚 电子书资源
        </button>
      </div>

      {activeTab !== 'skills' && (
        <div className="view-toggle">
          <button
            className={`view-btn ${viewMode === 'card' ? 'active' : ''}`}
            onClick={() => setViewMode('card')}
          >
            📦 卡片视图
          </button>
          <button
            className={`view-btn ${viewMode === 'list' ? 'active' : ''}`}
            onClick={() => setViewMode('list')}
          >
            📋 列表视图
          </button>
        </div>
      )}

      <div className={viewMode === 'card' ? 'card-grid' : 'list-view'}>
        {activeTab === 'tools' && data.writing.tools.map(tool => (
          viewMode === 'card' ? (
            <ToolCard key={tool.id} item={tool} />
          ) : (
            <div key={tool.id} className="list-item">
              <span>{tool.name}</span>
              <span className="list-desc">{tool.description}</span>
              <a href={tool.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
            </div>
          )
        ))}

        {activeTab === 'platforms' && data.writing.platforms.map(platform => (
          viewMode === 'card' ? (
            <ToolCard key={platform.id} item={platform} />
          ) : (
            <div key={platform.id} className="list-item">
              <span>{platform.name}</span>
              <span className="list-desc">{platform.description}</span>
              <a href={platform.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
            </div>
          )
        ))}

        {activeTab === 'skills' && (
          <div className="skills-section">
            <div className="skill-category">
              <h3>📝 短篇小说技巧</h3>
              {data.writing.skills.short_story.map(skill => (
                <div key={skill.id} className="skill-item">
                  <h4>{skill.title}</h4>
                  <p>{skill.content}</p>
                </div>
              ))}
            </div>

            <div className="skill-category">
              <h3>📖 长篇小说技巧</h3>
              {data.writing.skills.novel.map(skill => (
                <div key={skill.id} className="skill-item">
                  <h4>{skill.title}</h4>
                  <p>{skill.content}</p>
                </div>
              ))}
            </div>

            <div className="skill-category">
              <h3>✨ 通用写作技巧</h3>
              {data.writing.skills.general.map(skill => (
                <div key={skill.id} className="skill-item">
                  <h4>{skill.title}</h4>
                  <p>{skill.content}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {activeTab === 'ebooks' && data.writing.ebooks.map(ebook => (
          viewMode === 'card' ? (
            <ToolCard key={ebook.id} item={ebook} />
          ) : (
            <div key={ebook.id} className="list-item">
              <span>{ebook.name}</span>
              <span className="list-desc">{ebook.description}</span>
              <a href={ebook.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
            </div>
          )
        ))}
      </div>
    </div>
  );
}

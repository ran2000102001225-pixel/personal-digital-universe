import { useState } from 'react';
import data from '../data/data.json';

export function Finance() {
  const [activeTab, setActiveTab] = useState<'basics' | 'stocks' | 'tools' | 'mac' | 'online' | 'appdev'>('basics');

  return (
    <div className="finance-page">
      <header className="page-header">
        <h1>💰 金融知识</h1>
        <p>学习金融基础知识，掌握投资技巧</p>
      </header>

      <div className="tabs">
        <button
          className={`tab-btn ${activeTab === 'basics' ? 'active' : ''}`}
          onClick={() => setActiveTab('basics')}
        >
          📖 基础知识
        </button>
        <button
          className={`tab-btn ${activeTab === 'stocks' ? 'active' : ''}`}
          onClick={() => setActiveTab('stocks')}
        >
          📈 股票平台
        </button>
        <button
          className={`tab-btn ${activeTab === 'tools' ? 'active' : ''}`}
          onClick={() => setActiveTab('tools')}
        >
          🛠️ 投资工具
        </button>
        <button
          className={`tab-btn ${activeTab === 'mac' ? 'active' : ''}`}
          onClick={() => setActiveTab('mac')}
        >
          💻 Mac工具
        </button>
        <button
          className={`tab-btn ${activeTab === 'online' ? 'active' : ''}`}
          onClick={() => setActiveTab('online')}
        >
          🌐 线上资源
        </button>
        <button
          className={`tab-btn ${activeTab === 'appdev' ? 'active' : ''}`}
          onClick={() => setActiveTab('appdev')}
        >
          📱 App开发
        </button>
      </div>

      {activeTab === 'basics' && (
        <div className="content-section">
          {data.finance.basics.map(item => (
            <div key={item.id} className="info-card">
              <h3>{item.title}</h3>
              <p>{item.content}</p>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'stocks' && (
        <div className="card-grid">
          {data.finance.stockPlatforms.map(platform => (
            <div key={platform.id} className="card">
              <img src={platform.image} alt={platform.name} loading="lazy" />
              <div className="card-content">
                <h3>{platform.name}</h3>
                <p>{platform.description}</p>
                <a href={platform.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
              </div>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'tools' && (
        <div className="card-grid">
          {data.finance.investmentTools.map(tool => (
            <div key={tool.id} className="card">
              <img src={tool.image} alt={tool.name} loading="lazy" />
              <div className="card-content">
                <h3>{tool.name}</h3>
                <p>{tool.description}</p>
                <a href={tool.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
              </div>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'mac' && (
        <div className="list-section">
          {data.finance.macTools.map(tool => (
            <div key={tool.id} className="list-item">
              <span className="badge">{tool.category}</span>
              <span>{tool.name}</span>
              <span className="list-desc">{tool.description}</span>
              <a href={tool.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'online' && (
        <div className="list-section">
          {data.finance.onlineResources.map(resource => (
            <div key={resource.id} className="list-item">
              <span className="badge">{resource.category}</span>
              <span>{resource.name}</span>
              <span className="list-desc">{resource.description}</span>
              <a href={resource.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'appdev' && (
        <div className="content-section">
          {data.finance.appDev.map(step => (
            <div key={step.id} className="info-card">
              <h3>{step.title}</h3>
              <p>{step.content}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

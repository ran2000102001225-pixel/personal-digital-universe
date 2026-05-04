import data from '../data/data.json';

export function Werewolf() {
  return (
    <div className="werewolf-page">
      <header className="page-header">
        <h1>🐺 桌游世界</h1>
        <p>狼人杀及各类热门桌游，点击即可在线游玩</p>
      </header>

      <div className="game-section">
        <h2>🎮 在线桌游</h2>
        <div className="game-grid">
          {data.werewolf.onlineGames.map(game => (
            <div key={game.id} className="game-card">
              <img src={game.image} alt={game.name} loading="lazy" />
              <div className="game-content">
                <h3>{game.name}</h3>
                <span className="game-type">{game.type}</span>
                <p>{game.description}</p>
                {game.playable ? (
                  <a
                    href={game.play_link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="play-btn"
                  >
                    🎯 立即游玩
                  </a>
                ) : (
                  <a
                    href={game.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="info-btn"
                  >
                    🔗 了解更多
                  </a>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="rules-section">
        <h2>📖 狼人杀规则简介</h2>
        <div className="rules-card">
          <p>{data.werewolf.rules}</p>
        </div>
      </div>

      <div className="tips-section">
        <h2>💡 游戏技巧</h2>
        <div className="tips-list">
          {data.werewolf.tips.map((tip, index) => (
            <div key={index} className="tip-item">
              • {tip}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

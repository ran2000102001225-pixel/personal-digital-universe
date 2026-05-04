import { Link, useLocation } from 'react-router-dom';
import data from '../data/data.json';

export function Navbar() {
  const location = useLocation();

  const navItems = [
    { id: 'podcast', name: '播客', icon: '🎙️' },
    { id: 'movie', name: '电影', icon: '🎬' },
    { id: 'game', name: '游戏', icon: '🎮' },
    { id: 'travel', name: '旅行', icon: '✈️' },
    { id: 'feminism', name: '女权', icon: '⚧️' },
    { id: 'programming', name: '编程', icon: '💻' },
    { id: 'freelance', name: '自由职业', icon: '👩‍💻' },
    { id: 'cooking', name: '厨艺', icon: '🍳' },
    { id: 'writing', name: '写作', icon: '✍️' },
    { id: 'script_kill', name: '剧本杀', icon: '🎭' },
    { id: 'variety', name: '综艺', icon: '🎬' },
    { id: 'werewolf', name: '狼人杀', icon: '🐺' },
    { id: 'finance', name: '金融', icon: '💰' },
    { id: 'language', name: '语言', icon: '🌍' },
    { id: 'notes', name: '笔记', icon: '📝' }
  ];

  return (
    <nav className="navbar">
      <div className="navbar-content">
        <Link to="/" className="navbar-logo">
          🌸 {data.site.title}
        </Link>
        
        <div className="navbar-links">
          {navItems.map(item => (
            <Link
              key={item.id}
              to={`/${item.id}`}
              className={`navbar-link ${location.pathname === `/${item.id}` ? 'active' : ''}`}
            >
              {item.icon} {item.name}
            </Link>
          ))}
        </div>
      </div>
    </nav>
  );
}

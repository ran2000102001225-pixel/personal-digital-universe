import { useParams } from 'react-router-dom';
import data from '../data/data.json';

export function GenericPage() {
  const { categoryId } = useParams<{ categoryId: string }>();
  const category = data.categories.find(c => c.id === categoryId);

  if (!category) {
    return (
      <div className="page-container">
        <h1>页面未找到</h1>
        <p>该板块正在建设中...</p>
      </div>
    );
  }

  return (
    <div className="generic-page">
      <header className="page-header">
        <h1>{category.icon} {category.name}</h1>
        <p>{category.description}</p>
      </header>

      <div className="coming-soon">
        <div className="coming-soon-content">
          <span className="icon">🚧</span>
          <h2>建设中</h2>
          <p>该板块正在积极开发中，敬请期待！</p>
        </div>
      </div>
    </div>
  );
}

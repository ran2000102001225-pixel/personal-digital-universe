import { CategoryCard } from '../components/CategoryCard';
import { SearchBox } from '../components/SearchBox';
import { Clock } from '../components/Clock';
import data from '../data/data.json';

export function Home() {
  return (
    <div className="home-page">
      <header className="hero">
        <h1>{data.site.title}</h1>
        <p>{data.site.subtitle}</p>
        <p className="hero-desc">{data.site.description}</p>
      </header>

      <div className="hero-content">
        <div className="search-section">
          <SearchBox />
        </div>
        <div className="clock-section">
          <Clock />
        </div>
      </div>

      <section className="categories">
        <h2>🌐 探索世界</h2>
        <div className="category-grid">
          {data.categories.map(category => (
            <CategoryCard key={category.id} category={category} />
          ))}
        </div>
      </section>
    </div>
  );
}

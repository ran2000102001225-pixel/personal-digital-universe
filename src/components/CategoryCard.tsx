import { Link } from 'react-router-dom';
import { Category } from '../types';

interface CategoryCardProps {
  category: Category;
}

export function CategoryCard({ category }: CategoryCardProps) {
  return (
    <Link to={category.link} className="category-card">
      <img
        src={category.image}
        alt={category.name}
        className="card-image"
        loading="lazy"
      />
      <div className="card-content">
        <h3>{category.icon} {category.name}</h3>
        <p>{category.description}</p>
        <span className="card-link">探索 →</span>
      </div>
    </Link>
  );
}

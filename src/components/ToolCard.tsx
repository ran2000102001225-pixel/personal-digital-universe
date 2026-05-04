import { WritingTool, WritingPlatform, EbookResource } from '../types';

interface ToolCardProps {
  item: WritingTool | WritingPlatform | EbookResource;
}

export function ToolCard({ item }: ToolCardProps) {
  return (
    <div className="card">
      <img
        src={item.image}
        alt={item.name}
        className="card-image"
        loading="lazy"
        onError={(e) => {
          const target = e.target as HTMLImageElement;
          target.src = `https://placehold.co/600x400/667EEA/FFFFFF?text=${encodeURIComponent(item.name || item.title || '')}`;
        }}
      />
      <div className="card-content">
        <h3>{item.name || item.title}</h3>
        <p>{item.description}</p>
        <a href={item.link} target="_blank" rel="noopener noreferrer">🔗 访问</a>
      </div>
    </div>
  );
}

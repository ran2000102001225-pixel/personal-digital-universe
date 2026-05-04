import data from '../data/data.json';

export function Footer() {
  return (
    <footer className="footer">
      <p>&copy; 2024 {data.site.title} | {data.site.subtitle}</p>
    </footer>
  );
}

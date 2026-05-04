import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Navbar } from './components/Navbar';
import { Footer } from './components/Footer';
import { Home } from './pages/Home';
import { Writing } from './pages/Writing';
import { Language } from './pages/Language';
import { Notes } from './pages/Notes';
import { Finance } from './pages/Finance';
import { Werewolf } from './pages/Werewolf';
import { GenericPage } from './pages/GenericPage';

function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <Navbar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/writing" element={<Writing />} />
            <Route path="/language" element={<Language />} />
            <Route path="/notes" element={<Notes />} />
            <Route path="/finance" element={<Finance />} />
            <Route path="/werewolf" element={<Werewolf />} />
            <Route path="/:categoryId" element={<GenericPage />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  );
}

export default App;

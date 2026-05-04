import { useState, useEffect } from 'react';
import { Sticker } from '../types';

export function StickerPanel() {
  const [stickers, setStickers] = useState<Sticker[]>([]);
  const [currentColor, setCurrentColor] = useState('#FFE4B5');

  const stickerColors = ['#FFE4B5', '#FFB6C1', '#98FB98', '#87CEEB', '#E6E6FA'];

  useEffect(() => {
    const saved = localStorage.getItem('stickers');
    if (saved) {
      setStickers(JSON.parse(saved));
    }
  }, []);

  const saveStickers = (newStickers: Sticker[]) => {
    setStickers(newStickers);
    localStorage.setItem('stickers', JSON.stringify(newStickers));
  };

  const addSticker = () => {
    const newSticker: Sticker = {
      id: Date.now(),
      content: '',
      color: currentColor
    };
    saveStickers([...stickers, newSticker]);
  };

  const updateSticker = (id: number, content: string) => {
    saveStickers(stickers.map(s => s.id === id ? { ...s, content } : s));
  };

  const deleteSticker = (id: number) => {
    saveStickers(stickers.filter(s => s.id !== id));
  };

  const setStickerColor = (color: string) => {
    setCurrentColor(color);
  };

  return (
    <div className="sticker-panel">
      <h3>🎨 便利贴</h3>
      <button className="btn btn-primary" style={{ width: '100%', marginBottom: '1rem' }} onClick={addSticker}>
        ➕ 添加便利贴
      </button>

      <div className="color-picker">
        {stickerColors.map(color => (
          <div
            key={color}
            className="color-option"
            style={{ background: color }}
            onClick={() => setStickerColor(color)}
          />
        ))}
      </div>

      <div id="stickers-container">
        {stickers.length === 0 ? (
          <p style={{ textAlign: 'center', color: 'var(--text-light)', padding: '2rem' }}>暂无便利贴</p>
        ) : (
          stickers.map(sticker => (
            <div key={sticker.id} className="sticker" style={{ background: sticker.color }}>
              <textarea
                placeholder="输入内容..."
                value={sticker.content}
                onChange={(e) => updateSticker(sticker.id, e.target.value)}
              />
              <div className="sticker-actions">
                <button className="sticker-action-btn" onClick={() => deleteSticker(sticker.id)}>🗑️</button>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

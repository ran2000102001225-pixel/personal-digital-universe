import { useState } from 'react';
import { Note } from '../types';
import { NoteEditor } from '../components/NoteEditor';
import { NoteSidebar } from '../components/NoteSidebar';
import { StickerPanel } from '../components/StickerPanel';

export function Notes() {
  const [selectedNote, setSelectedNote] = useState<Note | null>(null);

  return (
    <div className="notes-page">
      <header className="page-header">
        <h1>📝 我的笔记</h1>
        <p>记录想法，保存灵感，支持自动存档</p>
      </header>

      <div className="notes-layout">
        <NoteSidebar selectedNote={selectedNote} onSelectNote={setSelectedNote} />
        <NoteEditor selectedNote={selectedNote} onSelectNote={setSelectedNote} />
        <StickerPanel />
      </div>
    </div>
  );
}

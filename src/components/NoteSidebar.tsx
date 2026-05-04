import { Note } from '../types';
import { useNotes } from '../hooks/useNotes';

interface NoteSidebarProps {
  selectedNote: Note | null;
  onSelectNote: (note: Note) => void;
}

export function NoteSidebar({ selectedNote, onSelectNote }: NoteSidebarProps) {
  const { notes, loading, error } = useNotes();

  if (loading) {
    return (
      <div className="notes-sidebar">
        <h3>📋 笔记列表</h3>
        <div className="empty-state">
          <p>加载中...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="notes-sidebar">
        <h3>📋 笔记列表</h3>
        <div className="empty-state">
          <p>{error}</p>
        </div>
      </div>
    );
  }

  if (notes.length === 0) {
    return (
      <div className="notes-sidebar">
        <h3>📋 笔记列表</h3>
        <div className="empty-state">
          <p>暂无笔记，点击右侧创建</p>
        </div>
      </div>
    );
  }

  const formatDate = (dateStr: string) => {
    const date = new Date(dateStr);
    return date.toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  };

  return (
    <div className="notes-sidebar">
      <h3>📋 笔记列表</h3>
      <div id="notes-list">
        {notes.map(note => (
          <div
            key={note.id}
            className={`note-item ${selectedNote?.id === note.id ? 'active' : ''}`}
            onClick={() => onSelectNote(note)}
          >
            <h4>{note.title}</h4>
            <p>{note.content.substring(0, 50)}{note.content.length > 50 ? '...' : ''}</p>
            <span className="date">{formatDate(note.created_at)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

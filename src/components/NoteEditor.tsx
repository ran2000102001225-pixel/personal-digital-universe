import { useState, useEffect, useCallback } from 'react';
import { Note } from '../types';
import { useNotes } from '../hooks/useNotes';

interface NoteEditorProps {
  selectedNote: Note | null;
  onSelectNote: (note: Note | null) => void;
}

export function NoteEditor({ selectedNote, onSelectNote }: NoteEditorProps) {
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [saveStatus, setSaveStatus] = useState<'saved' | 'saving'>('saved');
  const { addNote, editNote, removeNote } = useNotes();

  useEffect(() => {
    if (selectedNote) {
      setTitle(selectedNote.title);
      setContent(selectedNote.content);
    } else {
      setTitle('');
      setContent('');
    }
  }, [selectedNote]);

  const handleSave = useCallback(async () => {
    if (!title.trim() || !content.trim()) return;

    setSaveStatus('saving');
    let success = false;

    if (selectedNote) {
      success = await editNote(selectedNote.id, title, content);
    } else {
      success = await addNote(title, content);
    }

    if (success) {
      setSaveStatus('saved');
      if (!selectedNote) {
        setTitle('');
        setContent('');
        onSelectNote(null);
      }
    } else {
      setSaveStatus('saved');
    }
  }, [title, content, selectedNote, addNote, editNote, onSelectNote]);

  const handleDelete = useCallback(async () => {
    if (!selectedNote || !confirm('确定要删除这条笔记吗？')) return;

    const success = await removeNote(selectedNote.id);
    if (success) {
      setTitle('');
      setContent('');
      onSelectNote(null);
    }
  }, [selectedNote, removeNote, onSelectNote]);

  const insertFormat = (type: string) => {
    const textarea = document.getElementById('note-content') as HTMLTextAreaElement;
    if (!textarea) return;

    const start = textarea.selectionStart;
    const end = textarea.selectionEnd;
    const selectedText = content.substring(start, end);

    let prefix = '';
    let suffix = '';

    switch (type) {
      case 'h1':
        prefix = '# ';
        break;
      case 'h2':
        prefix = '## ';
        break;
      case 'bold':
        prefix = '**';
        suffix = '**';
        break;
      case 'italic':
        prefix = '*';
        suffix = '*';
        break;
      case 'list':
        prefix = '- ';
        break;
    }

    const newText = content.substring(0, start) + prefix + selectedText + suffix + content.substring(end);
    setContent(newText);

    setTimeout(() => {
      textarea.focus();
      textarea.setSelectionRange(start + prefix.length, end + prefix.length);
    }, 0);
  };

  useEffect(() => {
    let timer: ReturnType<typeof setTimeout>;
    if (title.trim() && content.trim()) {
      timer = setTimeout(handleSave, 2000);
    }
    return () => clearTimeout(timer);
  }, [title, content, handleSave]);

  return (
    <div className="notes-editor">
      <div className="editor-header">
        <input
          type="text"
          id="note-title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="笔记标题..."
        />
        <div className="editor-actions">
          <button className="btn btn-secondary" onClick={() => onSelectNote(null)}>✏️ 新建</button>
          {selectedNote && (
            <button className="btn btn-danger" onClick={handleDelete}>🗑️ 删除</button>
          )}
        </div>
      </div>

      <div className="format-toolbar">
        <button className="format-btn" onClick={() => insertFormat('h1')}>📌 大标题</button>
        <button className="format-btn" onClick={() => insertFormat('h2')}>📍 小标题</button>
        <button className="format-btn" onClick={() => insertFormat('bold')}>** 粗体</button>
        <button className="format-btn" onClick={() => insertFormat('italic')}>* 斜体</button>
        <button className="format-btn" onClick={() => insertFormat('list')}>📝 列表</button>
      </div>

      <textarea
        id="note-content"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        placeholder="在这里输入笔记内容...&#10;&#10;支持格式：&#10;# 大标题&#10;## 小标题&#10;**粗体**&#10;*斜体*&#10;- 列表项"
      />

      <div className="auto-save-status">
        <span id="save-indicator" className={saveStatus}>
          {saveStatus === 'saving' ? '⏳ 保存中...' : '✓ 已保存'}
        </span>
      </div>
    </div>
  );
}

import { useState, useEffect, useCallback } from 'react';
import { Note } from '../types';
import { fetchNotes, createNote, updateNote, deleteNote } from '../api';

export function useNotes() {
  const [notes, setNotes] = useState<Note[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadNotes = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await fetchNotes();
      if (result.success) {
        setNotes(result.data);
      } else {
        setError('加载笔记失败');
      }
    } catch (err) {
      setError('加载笔记失败');
      console.error(err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadNotes();
  }, [loadNotes]);

  const addNote = useCallback(async (title: string, content: string) => {
    setLoading(true);
    setError(null);
    try {
      const result = await createNote(title, content);
      if (result.success) {
        await loadNotes();
        return true;
      } else {
        setError('创建笔记失败');
        return false;
      }
    } catch (err) {
      setError('创建笔记失败');
      console.error(err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadNotes]);

  const editNote = useCallback(async (id: number, title: string, content: string) => {
    setLoading(true);
    setError(null);
    try {
      const result = await updateNote(id, title, content);
      if (result.success) {
        await loadNotes();
        return true;
      } else {
        setError('更新笔记失败');
        return false;
      }
    } catch (err) {
      setError('更新笔记失败');
      console.error(err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadNotes]);

  const removeNote = useCallback(async (id: number) => {
    setLoading(true);
    setError(null);
    try {
      const result = await deleteNote(id);
      if (result.success) {
        await loadNotes();
        return true;
      } else {
        setError('删除笔记失败');
        return false;
      }
    } catch (err) {
      setError('删除笔记失败');
      console.error(err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [loadNotes]);

  return {
    notes,
    loading,
    error,
    addNote,
    editNote,
    removeNote,
    refreshNotes: loadNotes
  };
}

import { Note } from '../types';

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001';

export async function fetchNotes(): Promise<{ success: boolean; data: Note[] }> {
  try {
    const response = await fetch(`${BASE_URL}/api/notes`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch notes:', error);
    return { success: false, data: [] };
  }
}

export async function createNote(title: string, content: string): Promise<{ success: boolean; note_id?: number }> {
  try {
    const response = await fetch(`${BASE_URL}/api/notes`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title, content })
    });
    return await response.json();
  } catch (error) {
    console.error('Failed to create note:', error);
    return { success: false };
  }
}

export async function updateNote(noteId: number, title: string, content: string): Promise<{ success: boolean }> {
  try {
    const response = await fetch(`${BASE_URL}/api/notes/${noteId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title, content })
    });
    return await response.json();
  } catch (error) {
    console.error('Failed to update note:', error);
    return { success: false };
  }
}

export async function deleteNote(noteId: number): Promise<{ success: boolean }> {
  try {
    const response = await fetch(`${BASE_URL}/api/notes/${noteId}`, {
      method: 'DELETE'
    });
    return await response.json();
  } catch (error) {
    console.error('Failed to delete note:', error);
    return { success: false };
  }
}

export async function fetchTime(): Promise<{ success: boolean; data: { time: string; date: string; day_of_week: string; timestamp: number } }> {
  try {
    const response = await fetch(`${BASE_URL}/api/time`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch time:', error);
    const now = new Date();
    return {
      success: true,
      data: {
        time: now.toLocaleTimeString('zh-CN'),
        date: now.toLocaleDateString('zh-CN'),
        day_of_week: now.toLocaleDateString('zh-CN', { weekday: 'long' }),
        timestamp: Math.floor(now.getTime() / 1000)
      }
    };
  }
}

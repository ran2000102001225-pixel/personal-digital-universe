import { useState, useEffect, useCallback } from 'react';
import data from '../data/data.json';

export function SearchBox() {
  const [query, setQuery] = useState('');
  const [selectedEngine, setSelectedEngine] = useState('github');
  const [isListening, setIsListening] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [status, setStatus] = useState('');

  const searchUrls: Record<string, string> = {};
  data.searchEngines.forEach(engine => {
    searchUrls[engine.id] = engine.url;
  });

  const handleSearch = useCallback(() => {
    if (!query.trim()) {
      alert('请输入搜索内容');
      return;
    }
    const url = searchUrls[selectedEngine] + encodeURIComponent(query);
    window.open(url, '_blank');
  }, [query, selectedEngine, searchUrls]);

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };

  const startVoiceInput = useCallback(() => {
    if (!('webkitSpeechRecognition' in window || 'SpeechRecognition' in window)) {
      alert('您的浏览器不支持语音识别');
      return;
    }

    const SpeechRecognition = window.SpeechRecognition || (window as unknown as { webkitSpeechRecognition: typeof window.SpeechRecognition }).webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    recognition.lang = 'zh-CN';
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onresult = (event) => {
      const result = event.results[0][0].transcript;
      setQuery(result);
      setStatus('');
      setIsListening(false);
    };

    recognition.onerror = () => {
      setStatus('语音识别失败，请重试');
      setIsListening(false);
      setTimeout(() => setStatus(''), 3000);
    };

    recognition.onend = () => {
      setIsListening(false);
    };

    setIsListening(true);
    setStatus('🎤 正在听...');
    recognition.start();
  }, []);

  const toggleRecording = useCallback(async () => {
    if (isRecording) {
      setIsRecording(false);
      setStatus('录音已完成');
      setTimeout(() => setStatus(''), 2000);
      return;
    }

    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      setIsRecording(true);
      setStatus('🎙️ 正在录音...点击停止');
      
      // 简单实现，实际项目中会有完整的录音处理
      setTimeout(() => {
        stream.getTracks().forEach(track => track.stop());
      }, 30000); // 30秒自动停止
    } catch (error) {
      alert('无法访问麦克风，请检查权限设置');
    }
  }, [isRecording]);

  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (isRecording) {
        const target = e.target as HTMLElement;
        if (!target.closest('.search-btn')) {
          setIsRecording(false);
          setStatus('录音已完成');
          setTimeout(() => setStatus(''), 2000);
        }
      }
    };

    document.addEventListener('click', handleClickOutside);
    return () => document.removeEventListener('click', handleClickOutside);
  }, [isRecording]);

  return (
    <div className="search-container">
      <div className="search-box-wrapper">
        <div className="search-engine-selector">
          <select
            id="search-engine"
            value={selectedEngine}
            onChange={(e) => setSelectedEngine(e.target.value)}
          >
            {data.searchEngines.map(engine => (
              <option key={engine.id} value={engine.id}>
                {engine.name}
              </option>
            ))}
          </select>
        </div>
        <div className="search-input-wrapper">
          <input
            type="text"
            id="search-input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="搜索内容..."
          />
          <button
            id="voice-btn"
            className={`search-btn ${isListening ? 'active' : ''}`}
            onClick={startVoiceInput}
            title="语音输入"
          >
            🎤
          </button>
          <button
            id="record-btn"
            className={`search-btn record-btn ${isRecording ? 'active' : ''}`}
            onClick={toggleRecording}
            title="录音搜索"
          >
            🎙️
          </button>
          <button
            id="search-btn"
            className="search-btn main-btn"
            onClick={handleSearch}
          >
            🔍
          </button>
        </div>
        {status && <div id="voice-status" className="voice-status">{status}</div>}
      </div>
    </div>
  );
}

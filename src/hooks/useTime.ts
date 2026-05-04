import { useState, useEffect } from 'react';
import { fetchTime } from '../api';

export function useTime() {
  const [time, setTime] = useState('');
  const [date, setDate] = useState('');
  const [dayOfWeek, setDayOfWeek] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const updateTime = async () => {
      setLoading(true);
      try {
        const result = await fetchTime();
        if (result.success) {
          setTime(result.data.time);
          setDate(result.data.date);
          setDayOfWeek(result.data.day_of_week);
        } else {
          const now = new Date();
          setTime(now.toLocaleTimeString('zh-CN'));
          setDate(now.toLocaleDateString('zh-CN'));
          setDayOfWeek(now.toLocaleDateString('zh-CN', { weekday: 'long' }));
        }
      } catch (error) {
        const now = new Date();
        setTime(now.toLocaleTimeString('zh-CN'));
        setDate(now.toLocaleDateString('zh-CN'));
        setDayOfWeek(now.toLocaleDateString('zh-CN', { weekday: 'long' }));
      } finally {
        setLoading(false);
      }
    };

    updateTime();
    const interval = setInterval(updateTime, 1000);

    return () => clearInterval(interval);
  }, []);

  return { time, date, dayOfWeek, loading };
}

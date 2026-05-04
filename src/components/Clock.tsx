import { useTime } from '../hooks/useTime';

export function Clock() {
  const { time, date, dayOfWeek, loading } = useTime();

  if (loading) {
    return <div className="clock-container"><div className="clock">加载中...</div></div>;
  }

  return (
    <div className="clock-container">
      <div className="clock">
        <div className="clock-face">
          <div className="clock-hand hour-hand" id="hour-hand"></div>
          <div className="clock-hand minute-hand" id="minute-hand"></div>
          <div className="clock-hand second-hand" id="second-hand"></div>
          <div className="clock-center"></div>
        </div>
        <div className="digital-time">{time}</div>
        <div className="digital-date">{date} {dayOfWeek}</div>
      </div>
    </div>
  );
}

// src/pages/Dashboard.js
import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import axios from 'axios';
import { Layout, RefreshCw } from 'lucide-react';

export default function Dashboard() {
  const { state } = useLocation();
  const [strategies, setStrategies] = useState([]);
  const [positions, setPositions] = useState([]);
  const [selectedStrategy, setSelectedStrategy] = useState(null);

  useEffect(() => {
    axios.get('/api/strategies').then(res => setStrategies(res.data));
    axios.get('/api/positions').then(res => setPositions(res.data));
  }, []);

  return (
    <div style={{ display: 'flex', height: '100vh', fontFamily: 'sans-serif' }}>
      {/* Sidebar Panel */}
      <div style={{ width: '260px', borderRight: '1px solid #ddd', padding: '20px' }}>
        <p style={{ fontSize: '12px', color: 'gray' }}>BROKER: {state?.brokerId?.toUpperCase()}</p>
        <h3>Strategies</h3>
        {strategies.map(s => (
          <div key={s.id} onClick={() => setSelectedStrategy(s)} style={{ padding: '10px', cursor: 'pointer', borderRadius: '5px', backgroundColor: selectedStrategy?.id === s.id ? '#f0f7ff' : 'transparent' }}>
            {s.name}
          </div>
        ))}
      </div>

      {/* Main Content Panel */}
      <div style={{ flex: 1, padding: '30px', backgroundColor: '#f9f9f9' }}>
        <h2>Open Positions</h2>
        <div style={{ backgroundColor: 'white', borderRadius: '8px', border: '1px solid #eee', marginBottom: '30px' }}>
          <table style={{ width: '100%', textAlign: 'left', padding: '10px' }}>
             <thead><tr style={{ color: 'gray' }}><th>Symbol</th><th>Qty</th><th>P&L</th></tr></thead>
             <tbody>{positions.map((p, i) => (<tr key={i}><td>{p.symbol}</td><td>{p.qty}</td><td>{p.pnl}</td></tr>))}</tbody>
          </table>
        </div>
        {selectedStrategy && (
          <div style={{ backgroundColor: 'white', padding: '20px', borderRadius: '8px' }}>
             <h3>Config: {selectedStrategy.name}</h3>
             <button style={{ backgroundColor: '#10b981', color: 'white', border: 'none', padding: '12px 20px', borderRadius: '6px' }}>Start Monitoring</button>
          </div>
        )}
      </div>
    </div>
  );
}


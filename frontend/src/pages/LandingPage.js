// src/pages/LandingPage.js
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import { Activity, ShieldCheck } from 'lucide-react';

export default function LandingPage() {
  const [brokers, setBrokers] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    axios.get('/api/brokers').then(res => setBrokers(res.data));
  }, []);

  const handleConnect = async (id) => {
    try {
      await axios.post('/api/connect', { broker: id });
      // On success, navigate to the dashboard with the broker ID
      navigate('/dashboard', { state: { brokerId: id } });
    } catch (err) { alert("Connection failed"); }
  };

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundColor: '#0f172a', color: 'white' }}>
      <h1 style={{ marginBottom: '40px' }}>Select Broker</h1>
      <div style={{ display: 'flex', gap: '20px' }}>
        {brokers.map(b => (
          <div key={b.id} style={{ backgroundColor: '#1e293b', padding: '25px', borderRadius: '12px', textAlign: 'center', width: '180px' }}>
             <div style={{ marginBottom: '10px' }}>{b.type === 'shield' ? <ShieldCheck size={32} color={b.color}/> : <Activity size={32} color={b.color}/>}</div>
             <h3>{b.name}</h3>
             <button onClick={() => handleConnect(b.id)} style={{ backgroundColor: b.color, color: 'white', border: 'none', padding: '10px', width: '100%', borderRadius: '6px', cursor: 'pointer' }}>Connect</button>
          </div>
        ))}
      </div>
    </div>
  );
}



import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import BrokerCard from '../components/BrokerCard'; // Import the new component

export default function LandingPage() {
  const [brokers, setBrokers] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    axios.get('/api/brokers').then(res => setBrokers(res.data));
  }, []);

  const handleConnect = async (id) => {
    try {
      await axios.post('/api/connect', { broker: id });
      navigate('/dashboard', { state: { brokerId: id } });
    } catch (err) { 
      alert("Gateway Error: Backend unreachable"); 
    }
  };

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundColor: '#0f172a' }}>
      <h1 style={{ marginBottom: '40px', color: 'white', fontWeight: '300', letterSpacing: '1px' }}>
        Algo Terminal
      </h1>
      
      <div style={{ display: 'flex', gap: '25px' }}>
        {brokers.map(b => (
          <BrokerCard 
            key={b.id} 
            broker={b} 
            onConnect={handleConnect} 
          />
        ))}
      </div>
    </div>
  );
}



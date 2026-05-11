import React from 'react';
import { Activity, ShieldCheck } from 'lucide-react';

export default function BrokerCard({ broker, onConnect }) {
  const { id, name, color, type } = broker;

  return (
    <div style={{ 
      backgroundColor: '#1e293b', 
      padding: '30px', 
      borderRadius: '12px', 
      textAlign: 'center', 
      width: '190px', 
      border: '1px solid #334155',
      transition: 'transform 0.2s, border-color 0.2s',
      cursor: 'default'
    }}>
      <div style={{ marginBottom: '15px', display: 'flex', justifyContent: 'center' }}>
        {type === 'shield' ? (
          <ShieldCheck size={38} color={color} />
        ) : (
          <Activity size={38} color={color} />
        )}
      </div>
      
      <h3 style={{ margin: '0 0 20px 0', color: 'white', fontWeight: '500' }}>{name}</h3>
      
      <button 
        onClick={() => onConnect(id)} 
        style={{ 
          backgroundColor: color, 
          color: 'white', 
          border: 'none', 
          padding: '12px', 
          width: '100%', 
          borderRadius: '6px', 
          cursor: 'pointer', 
          fontWeight: 'bold',
          transition: 'opacity 0.2s'
        }}
        onMouseOver={(e) => e.target.style.opacity = '0.8'}
        onMouseOut={(e) => e.target.style.opacity = '1'}
      >
        Connect
      </button>
    </div>
  );
}



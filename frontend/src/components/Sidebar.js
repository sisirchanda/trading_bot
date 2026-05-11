import React from 'react';
import { Briefcase, Zap, LogOut, RefreshCw } from 'lucide-react';

const COLORS = { kiteOrange: '#ff5722', textGray: '#666', border: '#dfdfdf' };

export default function Sidebar({ activeTab, setActiveTab, onRefresh, isRefreshing, brokerId }) {
  return (
    <div style={{ width: '80px', borderRight: `1px solid ${COLORS.border}`, display: 'flex', flexDirection: 'column', alignItems: 'center', padding: '20px 0', backgroundColor: '#fff' }}>
      <img src="https://kite.zerodha.com/static/images/kite-logo.svg" alt="logo" style={{ width: '25px', marginBottom: '40px' }} />
      
      <NavIcon icon={<Briefcase size={22} />} label="Positions" active={activeTab === 'positions'} onClick={() => setActiveTab('positions')} />
      <NavIcon icon={<Zap size={22} />} label="Lab" active={activeTab === 'strategies'} onClick={() => setActiveTab('strategies')} />

      <div onClick={onRefresh} style={{ marginTop: '20px', cursor: 'pointer', textAlign: 'center', color: '#3b82f6' }}>
        <RefreshCw size={20} className={isRefreshing ? 'animate-spin' : ''} />
        <div style={{ fontSize: '10px', marginTop: '4px' }}>Sync</div>
      </div>

      <div style={{ marginTop: 'auto', textAlign: 'center' }}>
        <div style={{ fontSize: '9px', color: '#999', marginBottom: '10px' }}>{brokerId?.toUpperCase()}</div>
        <LogOut size={22} color={COLORS.textGray} style={{ cursor: 'pointer' }} />
      </div>
    </div>
  );
}

const NavIcon = ({ icon, label, active, onClick }) => (
  <div onClick={onClick} style={{ marginBottom: '25px', cursor: 'pointer', color: active ? COLORS.kiteOrange : COLORS.textGray, textAlign: 'center' }}>
    {icon}
    <div style={{ fontSize: '10px', marginTop: '4px' }}>{label}</div>
  </div>
);



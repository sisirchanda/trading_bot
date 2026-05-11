import React from 'react';

const COLORS = { green: '#4caf50', red: '#ff5722', border: '#dfdfdf', text: '#444' };

export default function PositionsTable({ positions }) {
  const totalPnL = positions.reduce((acc, p) => acc + p.pnl, 0);

  return (
    <div style={{ animation: 'fadeIn 0.4s ease-out' }}>
      <div style={{ borderBottom: `1px solid ${COLORS.border}`, paddingBottom: '15px', marginBottom: '20px' }}>
        <h2 style={{ fontSize: '20px', fontWeight: '500', color: COLORS.text }}>Positions ({positions.length})</h2>
      </div>

      <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '13px' }}>
        <thead>
          <tr style={{ textAlign: 'left', borderBottom: `1px solid ${COLORS.border}`, color: '#999' }}>
            <th style={{ padding: '12px', fontWeight: '400' }}>Product</th>
            <th style={{ padding: '12px', fontWeight: '400' }}>Instrument</th>
            <th style={{ padding: '12px', fontWeight: '400', textAlign: 'right' }}>Qty.</th>
            <th style={{ padding: '12px', fontWeight: '400', textAlign: 'right' }}>Avg. Cost</th>
            <th style={{ padding: '12px', fontWeight: '400', textAlign: 'right' }}>P&L</th>
          </tr>
        </thead>
        <tbody>
          {positions.map((p, i) => (
            <tr key={i} style={{ borderBottom: `1px solid ${COLORS.border}`, height: '50px' }}>
              <td style={{ padding: '12px' }}><span style={{ backgroundColor: '#f1f1f1', padding: '2px 5px', borderRadius: '2px', fontSize: '10px' }}>NRML</span></td>
              <td style={{ padding: '12px', fontWeight: '500' }}>{p.symbol}</td>
              <td style={{ padding: '12px', textAlign: 'right', color: p.qty < 0 ? COLORS.red : COLORS.green }}>{p.qty}</td>
              <td style={{ padding: '12px', textAlign: 'right' }}>{p.avg_price.toFixed(2)}</td>
              <td style={{ padding: '12px', textAlign: 'right', fontWeight: '500', color: p.pnl >= 0 ? COLORS.green : COLORS.red }}>
                {p.pnl >= 0 ? '+' : ''}{p.pnl.toFixed(2)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: '20px', borderTop: `2px solid ${COLORS.border}`, paddingTop: '15px' }}>
        <div style={{ textAlign: 'right' }}>
          <span style={{ color: '#999', marginRight: '10px' }}>Total P&L</span>
          <span style={{ fontSize: '22px', fontWeight: '500', color: totalPnL >= 0 ? COLORS.green : COLORS.red }}>
            {totalPnL >= 0 ? '+' : ''}{totalPnL.toFixed(2)}
          </span>
        </div>
      </div>
    </div>
  );
}



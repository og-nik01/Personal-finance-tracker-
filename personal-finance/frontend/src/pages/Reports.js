import React, { useState } from 'react';
import api from '../api/axios';

const now = new Date();

export default function Reports() {
  const [month, setMonth] = useState(now.getMonth() + 1);
  const [year, setYear] = useState(now.getFullYear());

  const download = async (format) => {
    const response = await api.get(`/reports/export/${format}`, {
      params: { month, year },
      responseType: 'blob',
    });
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `report_${month}_${year}.${format === 'excel' ? 'xlsx' : format}`);
    document.body.appendChild(link);
    link.click();
    link.remove();
  };

  return (
    <div style={{ padding: 24 }}>
      <h2>Reports & Analytics</h2>
      <div style={{ display: 'flex', gap: 8, marginBottom: 24 }}>
        <input type="number" min="1" max="12" value={month} onChange={(e) => setMonth(e.target.value)} />
        <input type="number" value={year} onChange={(e) => setYear(e.target.value)} />
      </div>
      <div style={{ display: 'flex', gap: 12 }}>
        <button onClick={() => download('pdf')}>Export PDF</button>
        <button onClick={() => download('csv')}>Export CSV</button>
        <button onClick={() => download('excel')}>Export Excel</button>
      </div>
    </div>
  );
}

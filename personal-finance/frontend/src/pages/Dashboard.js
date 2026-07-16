import React, { useEffect, useState } from 'react';
import { PieChart, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import api from '../api/axios';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#A28BFF', '#FF6699'];

export default function Dashboard() {
  const [report, setReport] = useState(null);

  useEffect(() => {
    const now = new Date();
    api
      .get('/reports/monthly', { params: { month: now.getMonth() + 1, year: now.getFullYear() } })
      .then((res) => setReport(res.data))
      .catch(() => {});
  }, []);

  if (!report) return <div style={{ padding: 24 }}>Loading dashboard...</div>;

  return (
    <div style={{ padding: 24 }}>
      <h2>Dashboard - {report.month}/{report.year}</h2>
      <div style={{ display: 'flex', gap: 24, marginBottom: 24 }}>
        <div><strong>Total Income:</strong> ₹{report.total_income}</div>
        <div><strong>Total Expense:</strong> ₹{report.total_expense}</div>
        <div><strong>Net Balance:</strong> ₹{report.net_balance}</div>
      </div>

      <h3>Category-wise Spending</h3>
      <ResponsiveContainer width="100%" height={320}>
        <PieChart>
          <Pie
            data={report.category_breakdown}
            dataKey="total"
            nameKey="category"
            cx="50%"
            cy="50%"
            outerRadius={110}
            label
          >
            {report.category_breakdown.map((_, index) => (
              <Cell key={index} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}

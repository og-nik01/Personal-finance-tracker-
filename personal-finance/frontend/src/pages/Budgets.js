import React, { useEffect, useState } from 'react';
import api from '../api/axios';

const now = new Date();
const empty = { category: '', monthly_limit: '', month: now.getMonth() + 1, year: now.getFullYear() };

export default function Budgets() {
  const [budgets, setBudgets] = useState([]);
  const [form, setForm] = useState(empty);

  const load = () => {
    api.get('/budgets').then((res) => setBudgets(res.data.results || res.data));
  };

  useEffect(load, []);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    await api.post('/budgets', form);
    setForm(empty);
    load();
  };

  const handleDelete = async (id) => {
    await api.delete(`/budgets/${id}`);
    load();
  };

  return (
    <div style={{ padding: 24 }}>
      <h2>Budgets</h2>

      <form onSubmit={handleSubmit} style={{ display: 'flex', gap: 8, marginBottom: 24, flexWrap: 'wrap' }}>
        <input name="category" placeholder="Category" value={form.category} onChange={handleChange} required />
        <input name="monthly_limit" type="number" step="0.01" placeholder="Monthly Limit" value={form.monthly_limit} onChange={handleChange} required />
        <input name="month" type="number" min="1" max="12" value={form.month} onChange={handleChange} required />
        <input name="year" type="number" value={form.year} onChange={handleChange} required />
        <button type="submit">Set Budget</button>
      </form>

      <table width="100%" cellPadding="6" style={{ borderCollapse: 'collapse' }}>
        <thead>
          <tr style={{ borderBottom: '2px solid #333' }}>
            <th>Category</th><th>Budget</th><th>Spent</th><th>Status</th><th></th>
          </tr>
        </thead>
        <tbody>
          {budgets.map((b) => (
            <tr key={b.id} style={{ borderBottom: '1px solid #ddd' }}>
              <td>{b.category}</td>
              <td>₹{b.monthly_limit}</td>
              <td>₹{b.spent}</td>
              <td style={{ color: b.status === 'Over Budget' ? 'red' : 'green' }}>{b.status}</td>
              <td><button onClick={() => handleDelete(b.id)}>Delete</button></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

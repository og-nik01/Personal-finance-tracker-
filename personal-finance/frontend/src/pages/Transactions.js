import React, { useEffect, useState } from 'react';
import api from '../api/axios';

const empty = { type: 'expense', category: '', amount: '', description: '', date: '' };

export default function Transactions() {
  const [transactions, setTransactions] = useState([]);
  const [form, setForm] = useState(empty);

  const load = () => {
    api.get('/transactions').then((res) => setTransactions(res.data.results || res.data));
  };

  useEffect(load, []);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    await api.post('/transactions', form);
    setForm(empty);
    load();
  };

  const handleDelete = async (id) => {
    await api.delete(`/transactions/${id}`);
    load();
  };

  return (
    <div style={{ padding: 24 }}>
      <h2>Transactions</h2>

      <form onSubmit={handleSubmit} style={{ display: 'flex', gap: 8, marginBottom: 24, flexWrap: 'wrap' }}>
        <select name="type" value={form.type} onChange={handleChange}>
          <option value="expense">Expense</option>
          <option value="income">Income</option>
        </select>
        <input name="category" placeholder="Category" value={form.category} onChange={handleChange} required />
        <input name="amount" type="number" step="0.01" placeholder="Amount" value={form.amount} onChange={handleChange} required />
        <input name="description" placeholder="Description" value={form.description} onChange={handleChange} />
        <input name="date" type="date" value={form.date} onChange={handleChange} required />
        <button type="submit">Add</button>
      </form>

      <table width="100%" cellPadding="6" style={{ borderCollapse: 'collapse' }}>
        <thead>
          <tr style={{ borderBottom: '2px solid #333' }}>
            <th>Date</th><th>Type</th><th>Category</th><th>Amount</th><th>Description</th><th></th>
          </tr>
        </thead>
        <tbody>
          {transactions.map((t) => (
            <tr key={t.id} style={{ borderBottom: '1px solid #ddd' }}>
              <td>{t.date}</td>
              <td>{t.type}</td>
              <td>{t.category}</td>
              <td>₹{t.amount}</td>
              <td>{t.description}</td>
              <td><button onClick={() => handleDelete(t.id)}>Delete</button></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

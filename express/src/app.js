const express = require('express');
const db = require('./db');
const app = express();
app.use(express.json());
const wrap = f => (q, r, next) => f(q, r).catch(next);
app.get('/api/products', wrap(async (q, r) =>
  r.json((await db.query('SELECT id,name,price FROM products'))[0])));
app.post('/api/products', wrap(async (q, r) => {
  const { name, price } = q.body;
  const [x] = await db.query('INSERT INTO products(name,price) VALUES(?,?)', [name, price]);
  r.status(201).json({ id: x.insertId, name, price });
}));
app.put('/api/products/:id', wrap(async (q, r) => {
  const { name, price } = q.body;
  const [x] = await db.query('UPDATE products SET name=?,price=? WHERE id=?', [name, price, q.params.id]);
  x.affectedRows ? r.json({ id: +q.params.id, name, price }) : r.sendStatus(404);
}));
app.delete('/api/products/:id', wrap(async (q, r) => {
  await db.query('DELETE FROM products WHERE id=?', [q.params.id]);
  r.sendStatus(204);
}));
module.exports = app;

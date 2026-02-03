const { useState, useEffect } = React;

function App() {
  const [expenses, setExpenses] = useState([]);
  const [category, setCategory] = useState("");
  const [sort, setSort] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function loadExpenses() {
    setLoading(true);
    try {
      const data = await fetchExpenses({ category, sort });
      setExpenses(data);
    } catch (err) {
      alert(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadExpenses();
  }, [category, sort]);

  async function handleSubmit(e) {
    e.preventDefault();

    const form = e.target;
    const amount = Number(form.amount.value);

  if (amount < 0) {
    setError("Amount cannot be negative");
    return;
  }

  if (!form.date.value) {
    setError("Date is required");
    return;
  }

  const expense = {
    amount,
    category: form.category.value,
    description: form.description.value,
    date: form.date.value,
  };


    await createExpense(expense);
    form.reset();
    loadExpenses();
  }

  const total = expenses.reduce((sum, e) => sum + Number(e.amount), 0);

  return (
    <div className="container">
      <h1>Expense Tracker</h1>

      <form onSubmit={handleSubmit}>
        <input name="amount" type="number" step="0.01" placeholder="Amount" required />
        <input name="category" placeholder="Category" required />
        <input name="description" placeholder="Description" />
        <input name="date" type="date" required />
        <button>Add Expense</button>
      </form>

      <div className="filters">
        <input
          placeholder="Filter by category"
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        />

        <select value={sort} onChange={(e) => setSort(e.target.value)}>
          <option value="">No sorting</option>
          <option value="date_desc">Newest first</option>
        </select>
      </div>

      {loading ? (
        <p>Loading...</p>
      ) : (
        <>
          <table>
            <thead>
              <tr>
                <th>Date</th>
                <th>Category</th>
                <th>Description</th>
                <th>Amount</th>
              </tr>
            </thead>
            <tbody>
              {expenses.map((e) => (
                <tr key={e.id}>
                  <td>{e.date}</td>
                  <td>{e.category}</td>
                  <td>{e.description}</td>
                  <td>₹{e.amount}</td>
                </tr>
              ))}
            </tbody>
          </table>

          <h3>Total: ₹{total.toFixed(2)}</h3>
        </>
      )}
    </div>
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);

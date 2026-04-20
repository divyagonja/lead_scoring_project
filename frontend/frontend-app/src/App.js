import { useState } from "react";

function App() {
  const [form, setForm] = useState({budget:"",interaction:"",time_spent:""});
  const [result, setResult] = useState(null);

  const handleSubmit = async () => {
    const query = new URLSearchParams(form).toString();
    const res = await fetch(`http://127.0.0.1:8000/predict?${query}`, {method:"POST"});
    const data = await res.json();
    setResult(data);
  };

  return (
    <div style={{padding:20}}>
      <h2>Lead Scoring</h2>
      <input placeholder="Budget" onChange={e=>setForm({...form,budget:e.target.value})}/>
      <input placeholder="Interaction" onChange={e=>setForm({...form,interaction:e.target.value})}/>
      <input placeholder="Time Spent" onChange={e=>setForm({...form,time_spent:e.target.value})}/>
      <button onClick={handleSubmit}>Predict</button>

      {result && (
        <div>
          <h3>Score: {result.score}%</h3>
          <h3>Category: {result.category}</h3>
        </div>
      )}
    </div>
  );
}

export default App;

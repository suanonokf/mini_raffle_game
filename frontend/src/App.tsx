import React, { useState, useEffect } from 'react';
import logo from './logo.svg';
import './App.css';
import { play, type PlayResult } from "./api";

async function fetchCampaignName(id: number) {
    const response = await fetch(`http://127.0.0.1:5000/campaigns/${id}`);
    const data = await response.json();
    return data.campaign;
}

async function fetchStats(id: number) {
    const response = await fetch(`http://127.0.0.1:5000/campaigns/${id}/stats`);
    const data = await response.json();
    return data;
}

function App() {
  const [campaignName, setCampaignName] = useState("Raffle")
  const [stats, setStats] = useState<any>(null)
  const [name,setName] = useState("")
  const[phone,setPhone] = useState("")
  const[error,setError] = useState("")
  const[loading,setLoading] = useState(false)
  const[result,setResult] = useState<PlayResult|null>(null)

  useEffect(() => {
    fetchCampaignName(1).then(setCampaignName).catch(() => setCampaignName("Raffle"))
    fetchStats(1).then(setStats).catch(console.error)
  }, [])

  async function formHandler(e: React.FormEvent){
    e.preventDefault()
    setLoading(true)
    setError("")
    setResult(null)

    try{
      const res = await play(1,name,phone)

        setResult(res)
    }catch(error){
      setError("An error occured")
    }
    finally{
      setLoading(false)
    }
  }

  return(
    <div className="App-container">
      {stats && (
        <div className="App-banner">
          {stats.stock_remaining.map((item: any, index: number) => (
            <div key={index} className="Banner-item">
              {item.prize}: <span className="Banner-stock">{item.stock} left</span>
            </div>
          ))}
        </div>
      )}
      <div className="App-card">
        <h1 className="App-title">{campaignName}</h1>
        <form 
        onSubmit={formHandler}
        className="App-form"
        >
          <input 
          className="App-input"
          type="text" 
          placeholder='Name'
          value={name}
          onChange={(e)=>setName(e.target.value)}
          required
          />
          <input 
          className="App-input" 
          type="text" 
          placeholder='Phone Number'
          value={phone}
          onChange={(e)=>setPhone(e.target.value)}
          required
          />
          <button className="App-button" type='submit' disabled={loading}>
            {loading?"Playing....":"Play"}
          </button>
          {error && <p className="App-message App-error">{error}</p>}
          {result?.result=='won' && <p className="App-message">Congratulations, you won a {result.prize} !</p>}
          {result?.result=='lost' && <p className="App-message">Sorry you lost, try again tomorrow</p>}
          {result?.result=='already' && <p className="App-message">You have already played today, see you tomorrow</p>}
        </form>
      </div>
    </div>
  )
}

export default App;


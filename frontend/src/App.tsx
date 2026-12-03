import React, { useState } from 'react';
import logo from './logo.svg';
import './App.css';
import { play, type PlayResult } from "./api";

function App() {
  const [name,setName] = useState("")
  const[phone,setPhone] = useState("")
  const[error,setError] = useState("")
  const[loading,setLoading] = useState(false)
  const[result,setResult] = useState<PlayResult|null>(null)

  async function formHandler(e: React.FormEvent){
    e.preventDefault()
    setLoading(true)
    setError("")

    try{
      setResult(await play(1,name,phone))
      setLoading(false)
    }catch(error){
      setError("An error occured")
    }
    finally{
      setLoading(true)
    }
  }

  return(
    <form 
    onSubmit={formHandler}
    >
      <input 
      type="text" 
      placeholder='Name'
      value={name}
      onChange={(e)=>setName(e.target.value)}
      required
      />
      <input type="text" 
      placeholder='Phone Number'
      value={phone}
      onChange={(e)=>setPhone(e.target.value)}
      required
      />
      <button type='submit' disabled={loading}>
        {loading?"Playing....":"Play"}
      </button>
      {error && <p style={{color:"red"}}>{error}</p>}
      {result?.result=='won' && <p>Congratulations,you won a {result.prize} !</p>}
      {result?.result=='lost' && <p>Sorry you lost, try again tomorrow</p>}
    </form>
  )
}

export default App;

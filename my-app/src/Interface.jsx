import { useEffect, useState } from 'react'
import './App.css'

const apiUrl = (import.meta.env.VITE_API_URL || 'http://localhost:5001').replace(/\/$/, '')

function Interface() {
  const [dashboard, setDashboard] = useState(null)
  const [error, setError] = useState(false)

  useEffect(() => {
    const controller = new AbortController()

    async function loadDashboard() {
      try {
        const response = await fetch(`${apiUrl}/dashboard`, { signal: controller.signal })
        if (!response.ok) throw new Error('Request failed')
        setDashboard(await response.json())
      } catch (error) {
        if (error.name !== 'AbortError') setError(true)
      }
    }

    loadDashboard()
    return () => controller.abort()
  }, [])

  if (error) return <p className="status" role="alert">Could not connect to Python. Make sure the server is running.</p>
  if (!dashboard) return <p className="status">Loading dashboard…</p>

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <h1>{dashboard.app_name}</h1>
          <p>{dashboard.app_tag}</p>
        </div>
        <span className="profile">user profile</span>
      </header>
      <div className="app-body">
        <nav className="sidebar" aria-label="Main menu">
          <ul>
            {dashboard.menu.map((item) => (
              <li key={item.id}>
                {item.id === 0
                  ? <span className="menu-item active" aria-current="page">{item.label}</span>
                  : <span className="menu-item unavailable">{item.label}</span>}
              </li>
            ))}
          </ul>
        </nav>
        <main className="main-content">
          <h2>Dashboard</h2>
          <p>you're on the dashboard</p>
        </main>
      </div>
    </div>
  )
}

export default Interface

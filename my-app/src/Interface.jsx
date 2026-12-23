// Hooks manage the dashboard request and the component's loading state.
import { useEffect, useState } from 'react'
// Load the styles for the dashboard layout.
import './App.css'

// Use the configured backend or local server, without a trailing slash.
const apiUrl = (import.meta.env.VITE_API_URL || 'http://localhost:5001').replace(/\/$/, '')

const descriptions = {
  0: "You're on the dashboard.",
  1: 'View information about your income.',
  2: 'View information about your savings.',
  3: 'View information about your expenses.',
  4: 'Explore debt management.',
  5: 'Explore your financial planning.',
  6: 'Explore financial projections.',
}

// Fetch and render the dashboard supplied by the backend.
function Interface() {
  // A null dashboard represents a request that has not completed yet.
  const [dashboard, setDashboard] = useState(null)
  // Track connection failures separately from the dashboard data.
  const [error, setError] = useState(false)
  const [selectedId, setSelectedId] = useState(0)

  // Start one request for each mounted instance of the component.
  useEffect(() => {
    // Allow cleanup to cancel a request that is still in flight.
    const controller = new AbortController()

    // Retrieve the dashboard data and surface non-cancellation failures.
    async function loadDashboard() {
      try {
        // Associate the request with the component's cancellation signal.
        const response = await fetch(`${apiUrl}/dashboard`, { signal: controller.signal })
        // Treat HTTP error responses as failures rather than dashboard data.
        if (!response.ok) throw new Error('Request failed')
        // Store the parsed response so the dashboard can be rendered.
        setDashboard(await response.json())
      } catch (error) {
        // Unmounting intentionally aborts the request and is not an error to show.
        if (error.name !== 'AbortError') setError(true)
      }
    }

    // Begin loading immediately after the component mounts.
    loadDashboard()
    // Cancel outstanding work when the effect is cleaned up.
    return () => controller.abort()
  }, [])

  // Announce connection failures to assistive technology.
  if (error) return <p className="status" role="alert">Could not connect to Python. Make sure the server is running.</p>
  // Show a placeholder until the server supplies dashboard data.
  if (!dashboard) return <p className="status">Loading dashboard…</p>

  const selectedItem = dashboard.menu.find((item) => item.id === selectedId) || dashboard.menu[0]

  // Render the application shell once dashboard data is available.
  return (
    <div className="app-shell">
      {/* Show the server-provided name and tagline in the header. */}
      <header className="app-header">
        <div>
          <h1>{dashboard.app_name}</h1>
          <p>{dashboard.app_tag}</p>
        </div>
        <span className="profile">user profile</span>
      </header>
      <div className="app-body">
        {/* List the backend's menu entries in the main navigation. */}
        <nav className="sidebar" aria-label="Main menu">
          <ul>
            {dashboard.menu.map((item) => (
              <li key={item.id}>
                <button
                  type="button"
                  className={`menu-item${item.id === selectedItem?.id ? ' active' : ''}`}
                  aria-current={item.id === selectedItem?.id ? 'page' : undefined}
                  onClick={() => setSelectedId(item.id)}
                >
                  {item.label}
                </button>
              </li>
            ))}
          </ul>
        </nav>
        {/* Keep the current dashboard content separate from navigation. */}
        <main className="main-content">
          {selectedItem && <>
            <h2>{selectedItem.label}</h2>
            <p>{descriptions[selectedItem.id] || `Explore ${selectedItem.label}.`}</p>
          </>}
        </main>
      </div>
    </div>
  )
}

// Make the dashboard component available to the entry point.
export default Interface

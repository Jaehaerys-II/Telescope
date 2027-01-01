// Hooks manage the dashboard request and the component's loading state.
import { useEffect, useState } from 'react'
import { IncomeChart, ExpensesChart } from './charts'
// Load the styles for the dashboard layout.
import './App.css'

// Use the configured backend or local server, without a trailing slash.
const apiUrl = (import.meta.env.VITE_API_URL || 'http://localhost:5001').replace(/\/$/, '')

const descriptions = {
  0: 'A general view of your finances, pulled from every section, net worth included. Choose which widgets appear and in what order.',
  1: 'Record your jobs, hours, and pay rates, plus any other money coming in, including investment earnings. Log big changes here so your projections stay accurate.',
  2: "Set a target for each goal, track what you've saved, and see the monthly amount needed to get there.",
  3: 'Every expense in one place, split into fixed recurring (bills), flex recurring (food), and one-offs. See which category costs the most and where to cut back.',
  4: "See each debt's balance and interest rate, and follow a payoff plan that shows the order and the date each one is cleared.",
  5: 'Set long-term goals and map the path to them, with an AI assistant to help you plan.',
  6: 'A long-range view built from your actual data, monthly by default with custom periods. It shows your trajectory and where it falls short of your plan.',
  7: 'Link your investment accounts to follow value, returns, and allocation. Investing in-app comes later.',
}

const navDescriptors = {
  0: 'See where you stand across every section, arranged the way you want.',
  1: 'Track everything that comes in, mostly from your jobs and pay.',
  2: "See how much you've put away for each goal and what it takes to reach it.",
  3: 'See everything that goes out: bills, everyday spending, and one-offs.',
  4: 'See what you owe and when each balance hits zero.',
  5: 'Decide where you want to be and what it takes to get there.',
  6: 'See where your current habits will take you, month by month.',
  7: "See what your holdings are worth, how they've performed, and how they're split.",
}

// Fetch and render the dashboard supplied by the backend.
function Interface() {
  // A null dashboard represents a request that has not completed yet.
  const [dashboard, setDashboard] = useState(null)
  // Track connection failures separately from the dashboard data.
  const [error, setError] = useState(false)
  const [selectedId, setSelectedId] = useState(0)
  const [demoEnabled, setDemoEnabled] = useState(false)
  const [demo, setDemo] = useState(null)
  const [demoStatus, setDemoStatus] = useState('idle')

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

  useEffect(() => {
    if (!demoEnabled) return
    const controller = new AbortController()
    fetch(`${apiUrl}/api/demo`, { signal: controller.signal })
      .then((response) => {
        if (controller.signal.aborted) return null
        if (response.status === 404) { setDemoStatus('empty'); return null }
        if (!response.ok) throw new Error('Request failed')
        return response.json()
      })
      .then((data) => { if (data && !controller.signal.aborted) { setDemo(data); setDemoStatus('ready') } })
      .catch((error) => { if (error.name !== 'AbortError') setDemoStatus('error') })
    return () => controller.abort()
  }, [demoEnabled])

  // Announce connection failures to assistive technology.
  if (error) return <p className="status" role="alert">Could not connect to Python. Make sure the server is running.</p>
  // Show a placeholder until the server supplies dashboard data.
  if (!dashboard) return <p className="status">Loading dashboard…</p>

  const selectedItem = dashboard.menu.find((item) => item.id === selectedId) || dashboard.menu[0]
  const sectionName = (item) => item.id === 7 ? 'Investments' : item.label
  const menuOrder = [0, 1, 3, 2, 4, 7, 5, 6]
  const menu = [...dashboard.menu].sort((a, b) => menuOrder.indexOf(a.id) - menuOrder.indexOf(b.id))

  // Render the application shell once dashboard data is available.
  return (
    <div className="app-shell">
      {/* Show the server-provided name and tagline in the header. */}
      <header className="app-header">
        <div>
          <h1>{dashboard.app_name}</h1>
          <p>{dashboard.app_tag}</p>
        </div>
        <details className="profile">
          <summary>user profile</summary>
          <div className="profile-menu">
            <label>
              <input type="checkbox" checked={demoEnabled} onChange={(event) => {
                setDemoEnabled(event.target.checked)
                setDemo(null)
                setDemoStatus(event.target.checked ? 'loading' : 'idle')
              }} />
              Demo data
            </label>
          </div>
        </details>
      </header>
      <div className="app-body">
        {/* List the backend's menu entries in the main navigation. */}
        <nav className="sidebar" aria-label="Main menu">
          <ul>
            {menu.map((item) => (
              <li key={item.id}>
                <button
                  type="button"
                  className={`menu-item${item.id === selectedItem?.id ? ' active' : ''}`}
                  aria-current={item.id === selectedItem?.id ? 'page' : undefined}
                  onClick={() => setSelectedId(item.id)}
                >
                  <span>{sectionName(item)}</span>
                </button>
              </li>
            ))}
          </ul>
        </nav>
        {/* Keep the current dashboard content separate from navigation. */}
        <main className="main-content">
          {selectedItem && <>
            <h2>{sectionName(selectedItem)}</h2>
            {navDescriptors[selectedItem.id] && <p className="section-descriptor">{navDescriptors[selectedItem.id]}</p>}
            <p>{descriptions[selectedItem.id] || `Explore ${selectedItem.label}.`}</p>
            {[0, 1, 3].includes(selectedItem.id) ? <section className="demo-data">
              {!demoEnabled && <p className="section-status">Turn on demo data in user profile to explore the fictional charts.</p>}
              {demoEnabled && <>
              <h3>Fictional demo data{demo && ` — ${demo.user.name}`}</h3>
              {demoStatus === 'loading' && <p>Loading demo data…</p>}
              {demoStatus === 'empty' && <p>Demo data is not loaded. Run the seed command described in the README.</p>}
              {demoStatus === 'error' && <p role="alert">Could not load demo data.</p>}
              {demo && <>
                <p>Example data only. Income is shown after a fictional 15% tax.</p>
                {(selectedItem.id === 0 || selectedItem.id === 1) && <IncomeChart records={demo.income} />}
                {(selectedItem.id === 0 || selectedItem.id === 3) && <ExpensesChart records={demo.expenses} />}
              </>}
              </>}
            </section> : <p className="section-status">These features are planned and are not yet available in the web app.</p>}
          </>}
        </main>
      </div>
    </div>
  )
}

// Make the dashboard component available to the entry point.
export default Interface

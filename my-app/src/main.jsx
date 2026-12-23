// Enable React's development checks for the component tree.
import { StrictMode } from 'react'
// Create the React root attached to the document.
import { createRoot } from 'react-dom/client'
// Apply document-wide defaults before rendering the interface.
import './index.css'
// Import the dashboard's root component.
import Interface from './Interface.jsx'

// Mount the interface into the root element provided by the HTML page.
createRoot(document.getElementById('root')).render(
  // Wrap the application in development-time checks.
  <StrictMode>
    {/* Render the dashboard inside the root. */}
    <Interface />
  </StrictMode>,
)

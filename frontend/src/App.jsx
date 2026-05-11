import { Routes, Route } from 'react-router-dom'

import LoginPage from './pages/Login'
import BrokerSetupPage from './pages/BrokerSetup'
import DashboardPage from './pages/Dashboard'

function App() {
  return (
    <Routes>
      <Route path="/" element={<LoginPage />} />

      <Route
        path="/broker/setup"
        element={<BrokerSetupPage />}
      />

      <Route
        path="/dashboard"
        element={<DashboardPage />}
      />
    </Routes>
  )
}

export default App



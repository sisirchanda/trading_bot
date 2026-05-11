import Sidebar from './Sidebar'
import Header from './Header'
import StatCard from './widgets/StatCard'

function DashboardPage() {
  return (
    <div className="min-h-screen bg-[#020617] text-white flex">

      <Sidebar />

      <main className="flex-1 p-8">

        <Header />

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

          <StatCard
            title="Balance"
            value="₹ 5,00,000"
          />

          <StatCard
            title="Open Positions"
            value="4"
          />

          <StatCard
            title="Day P&L"
            value="+ ₹ 12,450"
          />
        </div>
      </main>
    </div>
  )
}

export default DashboardPage



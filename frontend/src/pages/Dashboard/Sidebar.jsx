function Sidebar() {
  return (
    <aside className="w-64 bg-[#111827] border-r border-gray-800 p-6">

      <h2 className="text-3xl font-bold mb-10">
        Trading Bot
      </h2>

      <nav className="space-y-4">

        <button className="block w-full text-left p-3 rounded-xl hover:bg-gray-800 transition-all">
          Dashboard
        </button>

        <button className="block w-full text-left p-3 rounded-xl hover:bg-gray-800 transition-all">
          Strategies
        </button>

        <button className="block w-full text-left p-3 rounded-xl hover:bg-gray-800 transition-all">
          Orders
        </button>

        <button className="block w-full text-left p-3 rounded-xl hover:bg-gray-800 transition-all">
          Positions
        </button>

        <button className="block w-full text-left p-3 rounded-xl hover:bg-gray-800 transition-all">
          Trade Book
        </button>
      </nav>
    </aside>
  )
}

export default Sidebar



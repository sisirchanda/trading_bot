function StatCard({
  title,
  value,
}) {
  return (
    <div className="bg-[#111827] border border-gray-800 rounded-3xl p-6">

      <p className="text-gray-400 mb-2">
        {title}
      </p>

      <h2 className="text-4xl font-bold">
        {value}
      </h2>
    </div>
  )
}

export default StatCard



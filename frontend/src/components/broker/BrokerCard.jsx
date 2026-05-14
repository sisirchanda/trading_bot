function BrokerCard({ broker, selected, onSelect }) {
  return (
    <button
      type="button"
      onClick={() => onSelect(broker)}
      className={`
        p-4 rounded-2xl border transition-all capitalize
        ${selected
          ? 'border-blue-500 bg-blue-500/10'
          : 'border-gray-700 bg-[#111827]'}
      `}
    >
      {broker}
    </button>
  )
}

export default BrokerCard


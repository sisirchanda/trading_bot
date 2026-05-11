import useAuthStore from '../../store/authStore'
import BrokerCard from './BrokerCard'

const brokers = [
  '5paisa',
  'zerodha',
  'angelone',
  'upstox',
]

function BrokerSelector() {
  const { broker, setBroker } = useAuthStore()

  return (
    <div className="grid grid-cols-2 gap-4 mt-6">
      {brokers.map((item) => (
        <BrokerCard
          key={item}
          broker={item}
          selected={broker === item}
          onSelect={setBroker}
        />
      ))}
    </div>
  )
}

export default BrokerSelector



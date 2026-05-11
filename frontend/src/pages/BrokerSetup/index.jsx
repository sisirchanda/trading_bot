import useAuthStore from '../../store/authStore'

import FivePaisaForm from '../../components/broker/forms/FivePaisaForm'
import ZerodhaForm from '../../components/broker/forms/ZerodhaForm'

function BrokerSetupPage() {
  const { broker } = useAuthStore()

  const renderForm = () => {
    switch (broker) {
      case '5paisa':
        return <FivePaisaForm />

      case 'zerodha':
        return <ZerodhaForm />

      default:
        return <FivePaisaForm />
    }
  }

  return (
    <div className="min-h-screen bg-[#020617] text-white p-8">
      <div className="max-w-2xl mx-auto bg-[#111827] border border-gray-800 p-8 rounded-3xl">

        <h1 className="text-4xl font-bold mb-2 capitalize">
          Configure {broker}
        </h1>

        <p className="text-gray-400 mb-8">
          Enter broker credentials
        </p>

        {renderForm()}
      </div>
    </div>
  )
}

export default BrokerSetupPage


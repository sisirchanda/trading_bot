import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useForm } from 'react-hook-form'

import BrokerSelector from '../../components/broker/BrokerSelector'
import Input from '../../components/common/Input'
import Button from '../../components/common/Button'

import useAuthStore from '../../store/authStore'
import { loginUser } from '../../services/auth'

function LoginPage() {
  const navigate = useNavigate()
  const { setToken, setUser } = useAuthStore()
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(false)

  const { register, handleSubmit } = useForm()

  const onSubmit = async (data) => {
    setError(null)
    setLoading(true)
    try {
      const response = await loginUser(data)
      setToken(response.access_token)
      setUser(response.user)
      navigate('/broker/setup')
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed. Please check your credentials.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#020617] text-white flex">

      <div className="hidden lg:flex flex-1 items-center justify-center border-r border-gray-800">
        <div>
          <h1 className="text-6xl font-bold mb-4">
            Trading Application
          </h1>
          <p className="text-gray-400 text-xl">
            Multi Broker Algo Trading Platform
          </p>
        </div>
      </div>

      <div className="flex-1 flex items-center justify-center p-8">
        <form
          onSubmit={handleSubmit(onSubmit)}
          className="w-full max-w-md bg-[#111827] border border-gray-800 p-8 rounded-3xl"
        >
          <h2 className="text-3xl font-bold mb-6">Login</h2>

          <div className="space-y-4">
            <Input
              placeholder="Email"
              register={register}
              name="email"
            />
            <Input
              placeholder="Password"
              register={register}
              name="password"
              type="password"
            />
          </div>

          <BrokerSelector />

          {/* Error message */}
          {error && (
            <p className="mt-4 text-red-400 text-sm text-center">
              {error}
            </p>
          )}

          <div className="mt-6">
            <Button type="submit" disabled={loading}>
              {loading ? 'Logging in...' : 'Login'}
            </Button>
          </div>
        </form>
      </div>

    </div>
  )
}

export default LoginPage


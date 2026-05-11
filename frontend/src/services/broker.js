import api from './api'

export const saveBrokerConfig = async (payload) => {
  const response = await api.post(
    '/broker/config',
    payload
  )

  return response.data
}



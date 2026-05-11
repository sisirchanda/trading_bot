import { create } from 'zustand'

const useAuthStore = create((set) => ({
  token: null,
  broker: '5paisa',
  user: null,

  setToken: (token) => set({ token }),

  setBroker: (broker) => set({ broker }),

  setUser: (user) => set({ user }),

  logout: () =>
    set({
      token: null,
      user: null,
    }),
}))

export default useAuthStore



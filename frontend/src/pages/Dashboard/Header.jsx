import useAuthStore from '../../store/authStore'

function Header() {
  const { broker } = useAuthStore()

  return (
    <div className="flex items-center justify-between mb-8">

      <div>
        <h1 className="text-4xl font-bold">
          Dashboard
        </h1>
      </div>

      <div className="bg-green-500/10 border border-green-500 text-green-400 px-4 py-2 rounded-xl capitalize">
        Connected : {broker}
      </div>
    </div>
  )
}

export default Header


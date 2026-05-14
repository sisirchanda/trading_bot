function Button({ children, onClick, type = 'button', disabled = false }) {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className={`
        w-full p-3 rounded-xl font-semibold transition-all
        ${disabled
          ? 'bg-blue-800 cursor-not-allowed opacity-60'
          : 'bg-blue-600 hover:bg-blue-700 cursor-pointer'}
      `}
    >
      {children}
    </button>
  )
}

export default Button



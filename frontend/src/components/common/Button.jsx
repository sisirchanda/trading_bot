function Button({
  children,
  onClick,
  type = 'button',
}) {
  return (
    <button
      type={type}
      onClick={onClick}
      className="w-full bg-blue-600 hover:bg-blue-700 transition-all p-3 rounded-xl font-semibold"
    >
      {children}
    </button>
  )
}

export default Button



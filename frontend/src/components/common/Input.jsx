function Input({
  type = 'text',
  placeholder,
  register,
  name,
}) {
  return (
    <input
      type={type}
      placeholder={placeholder}
      {...register(name)}
      className="w-full p-3 rounded-xl bg-[#0f172a] border border-gray-700 outline-none focus:border-blue-500"
    />
  )
}

export default Input



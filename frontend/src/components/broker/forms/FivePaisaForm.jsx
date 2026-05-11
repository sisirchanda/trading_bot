import { useForm } from 'react-hook-form'

import Input from '../../common/Input'
import Button from '../../common/Button'

import { saveBrokerConfig } from '../../../services/broker'

function FivePaisaForm() {
  const {
    register,
    handleSubmit,
  } = useForm()

  const onSubmit = async (data) => {
    try {
      await saveBrokerConfig({
        broker: '5paisa',
        config: data,
      })

      alert('5Paisa configured successfully')
    }
    catch (err) {
      console.error(err)
    }
  }

  return (
    <form
      onSubmit={handleSubmit(onSubmit)}
      className="space-y-4"
    >
      <Input
        placeholder="API Key"
        register={register}
        name="api_key"
      />

      <Input
        placeholder="API Secret"
        register={register}
        name="api_secret"
      />

      <Input
        placeholder="User ID"
        register={register}
        name="user_id"
      />

      <Input
        placeholder="Password"
        register={register}
        name="password"
        type="password"
      />

      <Input
        placeholder="DOB"
        register={register}
        name="dob"
      />

      <Input
        placeholder="TOTP Secret"
        register={register}
        name="totp_secret"
      />

      <Button type="submit">
        Save Configuration
      </Button>
    </form>
  )
}

export default FivePaisaForm

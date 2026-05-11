import { useForm } from 'react-hook-form'

import Input from '../../common/Input'
import Button from '../../common/Button'

import { saveBrokerConfig } from '../../../services/broker'

function ZerodhaForm() {
  const {
    register,
    handleSubmit,
  } = useForm()

  const onSubmit = async (data) => {
    try {
      await saveBrokerConfig({
        broker: 'zerodha',
        config: data,
      })

      alert('Zerodha configured successfully')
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
        placeholder="Redirect URL"
        register={register}
        name="redirect_url"
      />

      <Button type="submit">
        Save Configuration
      </Button>
    </form>
  )
}

export default ZerodhaForm

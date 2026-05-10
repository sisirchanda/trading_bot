from pathlib import Path
import yaml


class Util:

    def __init__(self):
        current_dir = Path(__file__).resolve().parent
        root_dir = current_dir.parent.parent
        self.broker_config_path = root_dir / "cred" / "broker_configs.yaml"

    def load_config(self):
        
        if self.broker_config_path is None:
            raise ValueError(f"Broker configuration path is NOT set")

        if not self.broker_config_path.exists():
            raise FileNotFoundError(f"Config file not found at: {self.broker_config_path}")

        with open(self.broker_config_path, 'r') as file:
            try:
                return yaml.safe_load(file)
            except yaml.YAMLError as e:
                raise ValueError(f"Error while loading broker config with error = {e}")


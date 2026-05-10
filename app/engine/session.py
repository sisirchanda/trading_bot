class BrokerRegistry:
    """
    A centralized registry to manage broker sessions.
    This ensures that once a broker (like 5Paisa) is authenticated, 
    the same object is used by the FastAPI routes and the 
    background monitoring threads.
    """
    _instances = {}

    @classmethod
    def set_instance(cls, broker_name: str, instance):
        """Stores a live broker instance in memory."""
        cls._instances[broker_name.lower()] = instance

    @classmethod
    def get_instance(cls, broker_name: str):
        """Retrieves a live broker instance."""
        return cls._instances.get(broker_name.lower())

    @classmethod
    def has_session(cls, broker_name: str) -> bool:
        """Checks if a session already exists."""
        return broker_name.lower() in cls._instances

    @classmethod
    def remove_session(cls, broker_name: str):
        """Clears a session (useful for logout)."""
        if cls.has_session(broker_name):
            del cls._instances[broker_name.lower()]


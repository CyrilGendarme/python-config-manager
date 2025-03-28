# As generic as possible


class KeyValueStore:
    """
    Generic key-value store for managing variables dynamically.
    """

    def __init__(self, var_names: list, defaults: dict):
        """
        :param var_names: List of valid variable names.
        :param defaults: Dictionary of default values.
        """
        self.var_names = var_names
        self.defaults = defaults
        self.vars = {var: defaults.get(var, None) for var in var_names}

    def get(self, key: str):
        """Retrieve a variable's value."""
        return self.vars.get(key)

    def set(self, key: str, value):
        """Set a variable's value."""
        if key in self.var_names:
            self.vars[key] = value

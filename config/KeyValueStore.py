class KeyValueStore:
    """
    Generic key-value store for managing variables dynamically.
    """

    def __init__(self, var_names: list, defaults: dict):
        """
        :param var_names: List of valid variable names.
        :param defaults: Dictionary of default values.
        """
        # Ensure that var_names is a list (if dict_keys is passed from a dictionary).
        self.var_names = list(var_names)
        self.defaults = defaults if isinstance(defaults, dict) else {}

        # Initialize 'vars' with default values from the 'defaults' dictionary.
        self.vars = {var: self.defaults.get(var, None) for var in self.var_names}

    def get(self, key: str):
        """Retrieve a variable's value."""
        return self.vars.get(key)

    def set(self, key: str, value):
        """Set a variable's value."""
        if key in self.var_names:
            self.vars[key] = value
        else:
            raise ValueError(f"Invalid key: {key} (attempt to set in a KeyValueStore)")

    def append(self, key: str, value):
        """
        Append a value to a list stored at the given key.
        If the key does not correspond to a list, raises an exception.
        """
        if key in self.var_names:
            current_value = self.vars.get(key)
            if isinstance(current_value, list):
                current_value.append(value)
            else:
                raise ValueError(f"Cannot append to a non-list value for key: {key}")
        else:
            raise ValueError(
                f"Invalid key: {key} (attempt to append in a KeyValueStore)"
            )

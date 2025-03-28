from .KeyValueStore import KeyValueStore


class ResettableVars(KeyValueStore):
    """
    Shared variables manager that persists values in a config file.
    """

    def __init__(self, config_path: str, var_names: list, defaults: dict):
        """
        :param config_path: Path to the configuration file.
        :param var_names: List of shared variable names.
        :param defaults: Default values for the shared variables.
        """
        super().__init__(config_path, var_names, defaults)
        self._ensure_types()

    def reset_vars(self):
        """Reset all variables to their default values."""
        self.vars = {var: self.defaults.get(var, None) for var in self.var_names}

from .KeyValueStore import KeyValueStore


class ResettableVars(KeyValueStore):
    """
    Shared variables manager that persists values in a config file.
    """

    def __init__(self, var_names: list, defaults: dict):
        """
        :param config_path: Path to the configuration file.
        :param var_names: List of shared variable names.
        :param defaults: Default values for the shared variables.
        """
        super().__init__(var_names, defaults)

    def reset_vars(self):
        """Reset all variables to their default values."""
        self.vars = {var: self.defaults.get(var, None) for var in self.var_names}


if __name__ == "__main__":
    defaults = {
        "reels": ["fooReel"],
        "has_created_content": False,
        "creation_threads": [],
    }
    var_names = ["reels", "has_created_content", "creation_threads"]

    resettable_vars = ResettableVars(var_names, defaults)
    print(resettable_vars.get("reels"))
    print(resettable_vars.get("has_created_content"))
    resettable_vars.set("has_created_content", True)
    print(resettable_vars.get("has_created_content"))
    resettable_vars.reset_vars()
    print(resettable_vars.get("has_created_content"))

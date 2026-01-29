import ast
import os
from .KeyValueStore import KeyValueStore


class ConfigFromFile(KeyValueStore):
    """
    Key-Value store that loads and saves data from a config file.
    """

    def __init__(
        self,
        config_path: str,
        var_names: list,
        defaults: dict,
        separator: str = " = ",
        encoding: str = "utf-8",
    ):
        """
        :param config_path: Path to the configuration file.
        :param var_names: List of valid configuration keys.
        :param defaults: Dictionary of default values.
        :param separator: Separator used in the config file.
        """
        self.config_path = config_path
        self.separator = separator
        self.encoding = encoding
        super().__init__(var_names, defaults)  # Initialize parent class
        self._load_config()

    def _load_config(self):
        """Loads configuration values from the file."""
        if os.path.exists(self.config_path):
            with open(self.config_path, "r", encoding=self.encoding) as file:
                for line in file:
                    if self.separator in line:
                        key, value = line.strip().split(self.separator, 1)
                        trimmed_key = key.strip()
                        if trimmed_key in self.var_names:
                            try:
                                self.vars[trimmed_key] = ast.literal_eval(value)
                            except (SyntaxError, ValueError):
                                print(
                                    f"Warning: Could not parse value for {trimmed_key}, using default."
                                )

    def save(self):
        """Saves the current configuration back to the file."""
        temp_path = self.config_path + ".tmp"
        with open(temp_path, "w", encoding=self.encoding) as file:
            for key, value in self.vars.items():
                file.write(f"{key} {self.separator} {repr(value)}\n")
        os.replace(temp_path, self.config_path)  # Atomic save


# Example usage
if __name__ == "__main__":
    APP_DIR = "/path/to/app"  # Replace with actual path
    CONFIG_FILE = "config.txt"
    CONFIG_FILE_SEPARATOR = "="
    DEFAULTS = {
        "config_1": "config_1_default_value",
        "config_2": "config_2_default_value",
    }

    project_name = "my_project"
    config_path = os.path.join(APP_DIR, project_name, CONFIG_FILE)
    config_vars = ["config_1", "config_2"]

    config = ConfigFromFile(config_path, config_vars, DEFAULTS, CONFIG_FILE_SEPARATOR)

    # Access config values
    print(f"config_path: {config.config_path}")
    test_value = config.get("config_1")
    print("config_1:", test_value)

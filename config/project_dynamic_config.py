import ast
import os

CONFIG_FILE_SEPARATOR = " = "


class ProjectConfig:
    def __init__(
        self,
        config_path: str,
        var_names: list,
        defaults: dict,
        separator: str = CONFIG_FILE_SEPARATOR,
    ):
        """
        Initialize the configuration loader.

        :param config_path: Path to the configuration file
        :param separator: Separator used in the config file (e.g., '=')
        :param var_names: List of possible variable names
        :param defaults: Default values for missing configuration keys
        """
        self.config_path = config_path
        self.separator = separator
        self.var_names = var_names
        self.defaults = defaults
        self.config_data = {}

        self._load_config()

    def _load_config(self):
        """Reads the configuration file and stores values in self.config_data."""
        if os.path.exists(self.config_path):
            with open(self.config_path, "r") as file:
                for line in file:
                    if self.separator in line:  # Skip malformed lines
                        key, value = line.strip().split(self.separator, 1)
                        trimmed_key = key.strip()
                        if trimmed_key in self.var_names:
                            self.config_data[trimmed_key] = ast.literal_eval(value)

        # Apply default values for missing keys
        for var in self.var_names:
            if var not in self.config_data:
                self.config_data[var] = self.defaults.get(var, None)

    def get(self, key: str):
        """Retrieve a configuration value."""
        return self.config_data.get(key)

    def set(self, key: str, value):
        """Set a configuration value."""
        if key in self.var_names:
            self.config_data[key] = value

    def save(self):
        """Save the current configuration back to the file."""
        with open(self.config_path, "w") as file:
            for key, value in self.config_data.items():
                file.write(f"{key} {self.separator} {repr(value)}\n")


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

    config = ProjectConfig(config_path, CONFIG_FILE_SEPARATOR, config_vars, DEFAULTS)

    # Access config values
    test_value = config.get("config_1")
    print("config_1:", test_value)

import ast
import os
import tempfile
from .KeyValueStore import KeyValueStore


class ConfigFromFileAuto(KeyValueStore):
    """
    Key-Value store that automatically reads variable names from the configuration file
    and generates defaults based on the file content.
    """

    def __init__(self, config_path: str, separator: str = " = "):
        """
        :param config_path: Path to the configuration file.
        :param separator: Separator used in the config file.
        """
        self.config_path = config_path
        self.separator = separator
        self.var_names = []  # Automatically gather from the file
        self.defaults = {}  # Defaults will be dynamically set
        super().__init__(self.var_names, self.defaults)
        self._load_config()

    def _load_config(self):
        """Loads configuration values from the file and automatically generates var_names and defaults."""
        if os.path.exists(self.config_path):
            with open(self.config_path, "r") as file:
                for line in file:
                    if self.separator in line:
                        key, value = line.strip().split(self.separator, 1)
                        trimmed_key = key.strip()
                        # Dynamically add keys to var_names if not already present
                        if trimmed_key not in self.var_names:
                            self.var_names.append(trimmed_key)

                        # Dynamically set default values or use the file's value
                        if trimmed_key not in self.vars:
                            self.vars[trimmed_key] = self._parse_value(value)

    def _parse_value(self, value):
        """Attempt to parse the value from the config file."""
        try:
            return ast.literal_eval(
                value
            )  # Safely evaluate the value (e.g., string, number, list, etc.)
        except (SyntaxError, ValueError):
            print(f"Warning: Could not parse value '{value}', using the raw value.")
            return value.strip()  # Return the raw string value if parsing fails

    def save(self):
        """Saves the current configuration back to the file."""
        temp_path = self.config_path + ".tmp"
        with open(temp_path, "w") as file:
            for key, value in self.vars.items():
                file.write(f"{key} {self.separator} {repr(value)}\n")
        os.replace(temp_path, self.config_path)  # Atomic save


if __name__ == "__main__":

    with tempfile.NamedTemporaryFile(delete=False, mode="w") as temp_file:
        config_content = """
        config_1 = 'value_1'
        config_2 = 42
        config_3 = [1, 2, 3]
        """
        temp_file.write(config_content)
        temp_file_path = temp_file.name
        print(f"Temporary config file created at: {temp_file_path}")

    try:
        config = ConfigFromFileAuto(temp_file_path, separator=" = ")

        print(f"config_1: {config.get('config_1')}")
        print(f"config_2: {config.get('config_2')}")
        print(f"config_3: {config.get('config_3')}")

        config.vars["config_2"] = 100
        config.save()

        print(f"Updated config_2: {config.get('config_2')}")

    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
            print(f"Temporary config file deleted: {temp_file_path}")

import ast
import os
from typing import Optional
from .KeyValueStore import KeyValueStore


class ConfigFromPythonFile(KeyValueStore):
    """
    Key-Value store that loads and saves data from a Python config file.
    """

    def __init__(
        self,
        config_path: str,
        var_names: Optional[list],
        defaults: dict,
        encoding: str = "utf-8",
    ):
        """
        :param config_path: Path to the Python config file (.py).
        :param var_names: List of valid configuration variable names.
        :param defaults: Dictionary of default values.
        :param encoding: File encoding.
        """
        self.config_path = config_path
        self.encoding = encoding
        super().__init__(var_names, defaults)
        self._load_config()

    def _load_config(self):
        """Loads configuration values from a Python file."""
        if not os.path.exists(self.config_path):
            return

        with open(self.config_path, "r", encoding=self.encoding) as file:
            try:
                tree = ast.parse(file.read(), filename=self.config_path)
            except SyntaxError as e:
                print(f"Warning: Invalid Python config file: {e}")
                return

        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        key = target.id
                        if key in self.var_names:
                            try:
                                value = ast.literal_eval(node.value)
                                self.vars[key] = value
                            except (ValueError, SyntaxError):
                                print(
                                    f"Warning: Could not parse value for {key}, using default."
                                )

    @staticmethod
    def get_var_names_from_file(config_path: str, encoding: str = "utf-8") -> list:
        """Returns variable names found in the Python config file."""
        if not os.path.exists(config_path):
            return []

        with open(config_path, "r", encoding=encoding) as file:
            try:
                tree = ast.parse(file.read(), filename=config_path)
            except SyntaxError:
                return []

        var_names = []
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        var_names.append(target.id)
        return var_names

    def save(self):
        """Saves the current configuration back to the Python file."""
        temp_path = self.config_path + ".tmp"

        with open(temp_path, "w", encoding=self.encoding) as file:
            file.write("# Auto-generated config file\n\n")
            for key, value in self.vars.items():
                file.write(f"{key} = {repr(value)}\n")

        os.replace(temp_path, self.config_path)

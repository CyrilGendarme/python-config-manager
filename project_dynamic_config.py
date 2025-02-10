## Store the config related to a specific project

import ast
import os
import sys

from hardcoded_config import (
    APP_DIR,
    CONFIG_FILE,
    CONFIG_FILE_SEPARATOR,
    CREDENTIALS_FILE,
)

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
submodules_path = os.path.join(base_dir, "submodules")
sys.path.extend([base_dir, submodules_path])


########## Path ##########
main_path = ""
credentials_file = ""

########## Config vars ##########
project = ""
config_1 = ""
config_2 = ""

### Default values for required fields ###
DEFAULTS = {
    "config_1": "config_1_default_value",
    "config_2": "config_2_default_value",
}


#
#
#
### Insights on possible data

# config_1 = what you want

# config_2 = what you need


#
#
#
### exemple of config file

# config_1 = "stuff"
# config_2 = "stuff"


def set_paths(project_name: str):
    global main_path
    global credentials_file
    global history_xlsx_file
    global manual_input_xlsx_file
    global project

    project = project_name
    main_path = os.path.join(APP_DIR, project_name)
    credentials_file = os.path.join(main_path, CREDENTIALS_FILE)


def get_config_from_file(
    config_path: str, separator: str = CONFIG_FILE_SEPARATOR
) -> dict:
    """Reads the configuration file and returns the parsed data."""
    config_data = {}

    if os.path.exists(config_path):
        with open(config_path, "r") as file:
            for line in file:
                if separator in line:  # Skip malformed lines
                    key, value = line.strip().split(separator, 1)
                    trimmed_key = key.strip()
                    config_data[trimmed_key] = ast.literal_eval(value)

    return config_data


def read_config_file(project_name: str):
    global config_1
    global config_2

    config_data = get_config_from_file(os.path.join(APP_DIR, project_name, CONFIG_FILE))

    # Populate the global variables with defaults if missing
    config_1 = config_data.get("config_1", DEFAULTS["config_1"])

    config_2 = config_data.get("config_2", DEFAULTS["config_2"])

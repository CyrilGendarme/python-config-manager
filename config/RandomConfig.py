import random


class RandomConfig:
    """
    Manages special configurations dynamically.
    """

    def __init__(self, shared_config: list, configs: dict):
        """
        :param shared_config: A list of shared configuration dictionaries.
        :param configs: A dictionary of named configurations.
        """
        self.shared_config = shared_config
        self.configs = configs

    def get_special_config(self, config_name: str):
        """
        Retrieves a special configuration based on the provided name.
        """
        if config_name in self.configs:
            return self.configs[config_name]
        raise ValueError(f"Unknown config: {config_name}")

    def get_special_config_content(
        self, config_name: str, pos: int | None = None, name: str | None = None
    ):
        """
        Retrieves specific content from a special configuration.

        :param config_name: The name of the configuration.
        :param pos: Position index of the config item.
        :param name: Name key of the config item.
        :return: The retrieved configuration content.
        """
        special_config_dicts = self.get_special_config(config_name)

        if name is not None:
            for item in special_config_dicts:
                if name in item:
                    return item[name]
            return f"No special config found for name: {name}"

        elif pos is not None:
            if 0 <= pos < len(special_config_dicts):
                return special_config_dicts[pos]
            else:
                raise IndexError("Position out of range.")

        else:
            return random.choice(special_config_dicts)


# Example Usage
if __name__ == "__main__":
    # Define shared and specific configurations at runtime
    shared_config = [{"settingA": False}, {"settingB": 20}, {"settingC": "value2"}]

    configs = {
        "RedditTopicMainScreenshot": [
            {
                "TextRemoved": {
                    "remove-elements": [
                        ".main shreddit-post .text-neutral-content[slot='text-body']"
                    ]
                }
            },
        ],
        "config2": shared_config,
        "config3": shared_config,
    }

    # Initialize manager dynamically
    config_manager = SpecialConfigManager(shared_config, configs)

    try:
        print(config_manager.get_special_config("RedditTopicMainScreenshot"))
        print(
            config_manager.get_special_config_content(
                "RedditTopicMainScreenshot", name="TextRemoved"
            )
        )
        print(config_manager.get_special_config_content("config2", pos=1))
        print(config_manager.get_special_config_content("config2"))  # Random choice
    except Exception as e:
        print("Error:", e)

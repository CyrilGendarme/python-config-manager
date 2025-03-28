## That module provides random config picked between mutliple possibilities, to allow A/B testing


def get_special_config(config_name):
    shared_config = [{"settingA": False}, {"settingB": 20}, {"settingC": "value2"}]

    match config_name:
        case "RedditTopicMainScreenshot":
            return [
                # {"None": {"remove-elements": []}},
                {
                    "TextRemoved": {
                        "remove-elements": [
                            ".main shreddit-post .text-neutral-content[slot='text-body']"
                        ]
                    }
                },
                # {"TextBlurred": "bar"},
            ]
        case "config2" | "config3":  # Exemple of common configuration
            return shared_config
        case _:
            raise ValueError(f"Unknown config: {config_name}")

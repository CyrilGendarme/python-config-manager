## Dynamic variables, shared accross the project (even submodules)

from ..ResettableVars import ResettableVars


defaults = {"reels": [], "has_created_content": False, "creation_threads": []}

var_names = ["reels", "has_created_content", "creation_threads"]


class ResettableVarsSingleton:
    _instance = None

    def __new__(cls):
        """
        Ensure that only one instance of ResettableVars is created.
        :param var_names: List of shared variable names (used only during first creation).
        :param defaults: Default values for the shared variables (used only during first creation).
        :return: The single instance of ResettableVars.
        """
        if cls._instance is None:
            cls._instance = ResettableVars(var_names, defaults)
        return cls._instance

    @staticmethod
    def get_instance():
        """Static method to access the singleton instance."""
        if ResettableVarsSingleton._instance is None:
            ResettableVarsSingleton()
        return ResettableVarsSingleton._instance

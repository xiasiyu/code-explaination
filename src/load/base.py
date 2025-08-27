from abc import ABC, abstractmethod


class BaseLoader(ABC):
    """Base class for all loaders."""

    def __init__(self, *args, **kwargs):
        pass

    @abstractmethod
    def load(self, *args, **kwargs):
        """Load the benchmarks."""
        raise NotImplementedError

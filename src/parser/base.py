from abc import ABC, abstractmethod


class BaseParser(ABC):
    def __init__(self, data):
        self.data = data
        self._parsed = None

    @abstractmethod
    def parse(self):
        raise NotImplementedError

    @property
    def parsed(self):
        if self._parsed is None:
            self._parsed = self.parse()
        return self._parsed

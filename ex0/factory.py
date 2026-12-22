from abc import ABC, abstractmethod
from ex0.creature import Creature, Flameling, Pyrodon, Aquahub, Torragon


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        ...


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return (Flameling())

    def create_evolved(self) -> Creature:
        return (Pyrodon())


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return (Aquahub())

    def create_evolved(self) -> Creature:
        return (Torragon())

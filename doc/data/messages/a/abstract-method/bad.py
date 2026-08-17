class Pet:
    def make_sound(self):
        raise NotImplementedError


class Cat(Pet):
    pass


import abc


class WildAnimal:
    @abc.abstractmethod
    def make_sound(self):
        pass


class Panther(WildAnimal):
    pass

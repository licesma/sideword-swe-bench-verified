import pickle

from django.core.signing import JSONSerializer as BaseJSONSerializer


class PickleSerializer:
    protocol = pickle.HIGHEST_PROTOCOL

    def dumps(self, obj):
        return pickle.dumps(obj, self.protocol)

    def loads(self, data):
        return pickle.loads(data)


JSONSerializer = BaseJSONSerializer

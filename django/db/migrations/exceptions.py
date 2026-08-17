from __future__ import unicode_literals

from django.db.utils import DatabaseError
from django.utils.encoding import python_2_unicode_compatible


class AmbiguityError(Exception):
    pass


class BadMigrationError(Exception):
    pass


class CircularDependencyError(Exception):
    pass


class InconsistentMigrationHistory(Exception):
    pass


class InvalidBasesError(ValueError):
    pass


class IrreversibleError(RuntimeError):
    pass


@python_2_unicode_compatible
class NodeNotFoundError(LookupError):

    def __init__(self, message, node, origin=None):
        self.message = message
        self.origin = origin
        self.node = node

    def __str__(self):
        return self.message

    def __repr__(self):
        return "NodeNotFoundError(%r)" % (self.node, )


class MigrationSchemaMissing(DatabaseError):
    pass


class InvalidMigrationPlan(ValueError):
    pass

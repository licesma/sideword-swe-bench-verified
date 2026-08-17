class BaseDatabaseClient(object):
    executable_name = None

    def __init__(self, connection):
        self.connection = connection

    def runshell(self):
        raise NotImplementedError('subclasses of BaseDatabaseClient must provide a runshell() method')

import threading

class ReaderWriterLock:
    """ A class to implement a reader-writer lock """

    def __init__(self):
        """ Creates the read_access and write_access locks """
        self.read_access = threading.Lock()
        self.write_access = threading.Lock()

    def acquire_read(self):
        """ Acquires read_access """
        self.read_access.acquire()

    def release_read(self):
        """ Releases read_access """
        self.read_access.release()

    def acquire_write(self):
        """ Acquires write_access """
        self.write_access.acquire()

    def release_write(self):
        """ Releases write_access """
        self.write_access.release()

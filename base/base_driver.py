from utils.logger import get_logger


class BaseDriver:
    def __init__(self, driver):
        self.driver = driver
        self.logger = get_logger(self.__class__.__name__)
        self.logger.debug(f"{self.__class__.__name__} initialized")

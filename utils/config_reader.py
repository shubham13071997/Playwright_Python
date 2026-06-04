import configparser
import os

config = configparser.RawConfigParser()

config_path = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "Configurations",
        "config.ini"
    )
)

print("Config Path:", config_path)

config.read(config_path)

print("Sections Found:", config.sections())


class ReadConfig:

    @staticmethod
    def getApplicationUrl():
        return config.get('CommonInfo', 'url')

    @staticmethod
    def getusername():
        return config.get('CommonInfo', 'username')

    @staticmethod
    def getpassword():
        return config.get('CommonInfo', 'password')
import configparser

from NSW.constants import ROOT_DIR

abs_path = f"{ROOT_DIR}/configuration/configuration.ini"
config = configparser.RawConfigParser()
config.read(abs_path)

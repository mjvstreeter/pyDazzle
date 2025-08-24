import configparser
import os
from pathlib import Path
from .config import DATA_PATH, CAL_PATH, AUTOMATION_OUTPUT_PATH
_ROOT = os.path.abspath(os.path.dirname(__file__))

def get_data(path):
    return DATA_PATH /  path



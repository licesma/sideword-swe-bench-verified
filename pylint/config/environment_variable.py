
import warnings

from pylint.config.find_default_config_files import find_pylintrc

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    PYLINTRC = find_pylintrc()

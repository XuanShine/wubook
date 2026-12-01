import sys
from importlib import import_module

sys.modules[__name__] = import_module("wubook.wubook_api")

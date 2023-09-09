from babel.messages import frontend as babel
from setuptools import setup

import utils.transport
import utils.session
setup(
    cmdclass={
        'compile_catalog': babel.compile_catalog,
        'extract_messages': babel.extract_messages,
        'init_catalog': babel.init_catalog,
        'update_catalog': babel.update_catalog,
    }
)

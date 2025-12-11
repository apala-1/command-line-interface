from setuptools import setup

setup(
    name='command-line-interface',
    version='0.1',
    py_modules=['app'],
    install_requires=['click',],
    entry_points='''
        [console_scripts]
        mycli=app:cli
    '''
),
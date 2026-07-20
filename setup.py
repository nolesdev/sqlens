from setuptools import setup, find_packages

setup(
    name='sqlens',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'click',
        'flask',
        'psycopg2-binary',
        'mysql-connector-python'
    ],
    entry_points={
        'console_scripts': [
            'sqlens=sqlens.cli:cli',
        ],
    },
)

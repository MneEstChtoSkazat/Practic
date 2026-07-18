from setuptools import setup, find_packages

setup(
    name='pract',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['PyYAML'],
    entry_points={
        'console_scripts': [
            'analyze-code = analyzer.cli:main'
        ]
    }
)
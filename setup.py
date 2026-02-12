from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name='multi-use-ai-agent',
    version='0.1',
    author='Balamurali Perumal',
    packages=find_packages(),
    install_requires=requirements,
)
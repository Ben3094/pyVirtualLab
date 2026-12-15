from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-16") as fh:
    install_requires = [line.strip() for line in fh.readlines()]

with open("tests_requirements.txt", "r", encoding="utf-16") as fh:
    test = [line.strip() for line in fh.readlines()]

setup(
    name='pyVirtualLab',
<<<<<<< HEAD
    version='0.2.124',
=======
    version='0.2.120',
>>>>>>> b74d46a663aad4e9c7163938bfbf70aa5f6e11e3
    author='Benjamin SAGGIN',
    description='An abstraction library for laboratory instruments',
    long_description=long_description,
    long_description_content_type="text/markdown",
    url='https://github.com/Ben3094/pyNewportController',
    project_urls = {
        "Bug Tracker": "https://github.com/Ben3094/pyNewportController/issues"
    },
    license='MIT',
    packages=find_packages(),
    install_requires=install_requires,
)
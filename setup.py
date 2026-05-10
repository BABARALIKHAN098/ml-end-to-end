from setuptools import setup,find_packages
from typing import List
hy='-e .'
def get_requirements(file_path:str)->List[str]:
    """ This function will install all the requriements mentioned in the requirements.txt file"""
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace('\n','') for req in requirements]
        if hy in requirements:
            requirements.remove(hy)
    return requirements







setup(
    name='Machine learning project',
    version='0.0.1',
    author='Babar Ali Khan',
    author_email='babaralikhanaiexpert098@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)
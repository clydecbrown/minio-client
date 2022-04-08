"""Setuptools control for minio_client library."""
from setuptools import find_packages, setup

from minio_client.package_name import __package_name__
from minio_client.version import __version__

with open("README.md", "rb") as f:
    LONG_DESCRIPTION = f.read().decode('utf-8')

# https://docs.python.org/3/distutils/setupscript.html#additional-meta-data
setup(
    name=__package_name__,
    packages=find_packages(),
    version=__version__,
    description="Python 3 client library for MinIO.",
    long_description=LONG_DESCRIPTION,
    long_description_content_type="text/markdown",
    author='Clyde Brown',
    author_email='clyde.c.brown@gmail.com',
    url="none",
    python_requires='>=3.6',  # This is universally available. Assume that everyone has it.
    install_requires=[  # https://packaging.python.org/discussions/install-requires-vs-requirements/
        # See also requirements.txt
        # These are the requirements to install the packaged application, omitting debug/lint tools.
        'func-timeout>=4.3.5',
        'minio>=7.1.2',
    ]
)

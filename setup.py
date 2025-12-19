from setuptools import setup, find_packages

setup(
    name="sephra",
    version="1.0.0",
    description="A Singularity-Tolerant Numeric Framework for Python",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Ali Alinezhad",
    author_email="Dtera89f@gmail.com",
    url="https://github.com/Dtera-dev/Sephra-Py",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
    python_requires='>=3.6',
)
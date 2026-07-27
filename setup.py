from setuptools import find_packages, setup  # type: ignore

setup(
    name="smart_clock",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "PyQt6>=6.4.0",
    ],
)

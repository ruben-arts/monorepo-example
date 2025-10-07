from setuptools import setup, find_packages

setup(
    name="package-b",
    version="0.1.0",
    description="Example package B for monorepo development",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "pandas", 
        "scipy",
    ],
    python_requires=">=3.8",
)
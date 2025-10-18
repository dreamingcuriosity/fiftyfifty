from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="fiftyfifty",
    version="0.1.0",
    author="ZaiperUnbound",
    author_email="altheahueteah@gmail.com",
    description="A random number shifting module",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/dreamingcuriosity/fiftyfifty",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[],
)

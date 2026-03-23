from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pytubezero",
    version="0.1.0",
    description="A modified, renamed version of pytubefix.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    packages=find_packages(include=["pytubezero", "pytubezero.*", "pyarmor_runtime_*"]),
    install_requires=["nodejs_wheel", "aiohttp"],
    entry_points={
        "console_scripts": [
            "pytubezero = pytubezero.cli:main",
        ]
    },
)

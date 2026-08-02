from setuptools import setup, find_packages

setup(
    name="robogame",
    version="0.1.0",
    description="Simple Pygame robot game from MOOC.FI exercise",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "pygame",
    ],
    entry_points={
        "console_scripts": [
            "robogame=robogame:main",
        ]
    },
)

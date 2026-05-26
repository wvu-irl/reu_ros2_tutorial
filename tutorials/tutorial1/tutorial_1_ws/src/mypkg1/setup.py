from setuptools import find_packages, setup
from glob import glob
import os

package_name = "mypkg1"


def files(path):
    return [f for f in glob(path, recursive=True) if os.path.isfile(f)]


setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/launch", files("launch/*")),
        # (f"share/{package_name}/config", files("config/*")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="robot",
    maintainer_email="np00004@mix.wvu.edu",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": ["talker = mypkg1.talker:main", "listener = mypkg1.listener:main"],
    },
)

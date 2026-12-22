import os
from glob import glob

from setuptools import setup, find_packages

package_name = "roboracer_tracks3d"


def tree(src):
    """(install_dir, [files]) for every folder under src, so worlds/models/tracks install as they are."""
    out = []
    for root, _, files in os.walk(src):
        if files:
            out.append((os.path.join("share", package_name, root), [os.path.join(root, f) for f in files]))
    return out


setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml", "README.md"]),
        ("share/" + package_name + "/launch", glob("launch/*.py")),
    ] + tree("worlds") + tree("models") + tree("tracks"),
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="IEEE RoboRacer team (AU)",
    description="3D training circuits + Gazebo worlds for the ICRA 2027 RoboRacer 3D race",
    license="MIT",
    entry_points={"console_scripts": [
        "stack3d_driver = roboracer_tracks3d.stack3d_driver:main",
        "gate_timer = roboracer_tracks3d.gate_timer:main",
    ]},
)

from setuptools import setup, find_packages

package_name = "roboracer_autonomy"
setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="IEEE RoboRacer team",
    description="RoboRacer driving stack",
    license="MIT",
    entry_points={
        "console_scripts": [
            "driver = roboracer_autonomy.driver_node:main",
            "ackermann_to_twist = roboracer_autonomy.ackermann_to_twist:main",
            "race_monitor = roboracer_autonomy.race_monitor:main",
        ],
    },
)

from setuptools import find_packages, setup

package_name = 'robot_status_monitor'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml', 'LICENSE']
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kapil',
    maintainer_email='kapilmeena2203@gmail.com',
    description='ROS 2 Python package for robot status monitoring',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'status_publisher = robot_status_monitor.status_publisher:main',
            'status_subscriber = robot_status_monitor.status_subscriber:main',
        ],
    },
)

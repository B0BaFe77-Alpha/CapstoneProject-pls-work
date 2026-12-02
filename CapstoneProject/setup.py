from setuptools import find_packages, setup

package_name = 'xarm_pygame_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='webot',
    maintainer_email='20147422@tafe.wa.edu.au',
    description='Capstone project ROS 2 Python package, pygame publisher connects to a ros2 subscriber that moves an xArm',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
     entry_points={
        'console_scripts': [
            'pygamepublisher = xarm_pygame_controller.pygamepublisher:main',
            'xarmsubscriber = xarm_pygame_controller.xarmsubscriber:main',
        ],
    },
)

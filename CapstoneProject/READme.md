# <your package name>
It is a pygame publishers that displays the x, y coordinatea and displays them on the window. it then publishers them to a subscriber that turns them into positions for the xArm.

## Overview
UML class diagram (xarm_toolkit) and sequence diagram (click → topic → arm).
![alt text](image.png)
(the sequence diagram is from the learning ,aterials as a screenshot, my code follows the same pattern so I included it rather then rewriting it.)
![alt text](class_diagram.png)
(This wasnt my best class diagram)



## Prerequisites
The following software and hardware are required:

## Software
Ubuntu 24.04, WSL2 or a Linux virtual machine.
ROS 2 Jazzy.
Python 3.
pip.
colcon.
Pygame.
xArm Python SDK.
HIDAPI.
## Hardware
UFactory xArm robotic arm.
xArm USB/HID connection.
For WSL2 users, USB device access may require usbipd-win to attach the xArm USB device to the Linux environment.

A suitable udev rule may also be required to configure USB device permissions.

## Installation

1. **Source your ROS 2 Jazzy environment:**
   ```bash
   source /opt/ros/jazzy/setup.bash
   ```

2. **Install system HID dependencies** (required for USB communication with the xArm):
   ```bash
   sudo apt update
   sudo apt install -y libhidapi-dev libusb-1.0-0-dev
   ```

3. **Install `xarm_toolkit` and Python dependencies:**
   Navigate to the `xarm_toolkit` directory and install it in editable mode with its `mock` and `dev` extras, along with `pygame` and the xArm SDK:
   ```bash
   cd ~/ros2_ws/src/xarm_toolkit
   pip install --break-system-packages -e ".[mock,dev]"
   pip install --break-system-packages pygame xarm-python-sdk hidapi
   ```
   
4. **Build the ROS 2 package:**
   Return to the root of your ROS 2 workspace, build `xarm_pygame_controller`, and source the overlay:
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select xarm_pygame_controller
   source install/setup.bash
   ```
## Running
Terminal 1: ros2 run <pkg> xarmsubscriber.py
Terminal 2: ros2 run <pkg> pygamepublisher.py
Terminal 3: ros2 node list / ros2 topic echo /target_xy


## Testing
## Testing

Run the automated test suite from the package directory using:
```bash
pytest -v
```

**Why no hardware is required:** 
The tests use the `mock` extra from `xarm_toolkit` (along with Python's `unittest.mock` / `pytest` fixtures) to simulate the xArm hardware interface. Rather than opening a physical USB/HID connection to a real robotic arm, the mock arm intercepts movement commands and verifies that the subscriber accurately converts incoming `(x, y)` ROS 2 messages into valid arm coordinates and API calls.
## Demo
<video controls src="Arm.mov" title="Title"></video>

## Licence
Your licence choice + licences of bundled dependencies it is liscend under the MIT License and the
dpendiecieas are as follows
It also relies on the following third-party dependencies, each governed by its own respective licence:
* **ROS 2 Jazzy (`rclpy`):** Apache License 2.0
* **Pygame:** GNU Lesser General Public License v2.1 (LGPL-2.1)
* **xArm Python SDK:** BSD 3-Clause License
* **HIDAPI (`hidapi`):** BSD / GPLv3 / HIDAPI License
* **`xarm_toolkit`:** Provided course toolkit (see `xarm_toolkit` package metadata)
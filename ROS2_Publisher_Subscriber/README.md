# Day 10 — ROS 2 Publisher–Subscriber: Robot Status Monitor

## Objective

Build a small ROS 2 Python application with two independent nodes:

- **Publisher node:** simulates robot health/status information and publishes it once per second.
- **Subscriber node:** listens for the status message and prints each received message.

The nodes communicate through the `/robot_status` topic using `std_msgs/msg/String`.

Example message:

`ONLINE | Battery: 85% | Mode: IDLE`

## Work completed

1. Created the ROS 2 workspace folder `Day_10_ROS2_Publisher_Subscriber`.
2. Created the `ament_python` package `robot_status_monitor` under `src/`.
3. Added package metadata in `package.xml`, including `rclpy` and `std_msgs`.
4. Configured `setup.py` with the two console-script entry points:
   - `status_publisher`
   - `status_subscriber`
5. Added the MIT license and package resource marker.
6. Implemented `status_publisher.py`:
   - Creates node `robot_status_publisher`.
   - Creates a publisher on `/robot_status`.
   - Uses a 1.0-second timer.
   - Publishes `ONLINE | Battery: 85% | Mode: IDLE`.
7. Implemented `status_subscriber.py`:
   - Creates node `robot_status_subscriber`.
   - Subscribes to `/robot_status`.
   - Prints received status messages through the ROS logger.
8. Ran Python syntax checks on both node files. No syntax errors were reported.
9. Confirmed the publisher file had 45 lines and the subscriber file had 39 lines.
10. Inspected the workspace tree and confirmed the package files were in the expected locations.

## Current stopping point

**The project is at the pre-build stage.** The package has not yet been built or run as a custom application.

The following work remains:

1. From the workspace root, source ROS 2 Jazzy:
   ```bash
   source /opt/ros/jazzy/setup.bash
   ```
2. Build the package:
   ```bash
   colcon build --symlink-install
   ```
3. If the build succeeds, source the workspace overlay:
   ```bash
   source install/setup.bash
   ```
4. Verify the executables:
   ```bash
   ros2 pkg executables robot_status_monitor
   ```
5. Open two terminals. In each terminal, source ROS 2 Jazzy and the workspace overlay.
6. Run the publisher in terminal 1:
   ```bash
   ros2 run robot_status_monitor status_publisher
   ```
7. Run the subscriber in terminal 2:
   ```bash
   ros2 run robot_status_monitor status_subscriber
   ```
8. Confirm that the subscriber receives the status once per second.
9. Inspect the topic:
   ```bash
   ros2 topic info /robot_status
   ros2 topic echo /robot_status
   ```

## Validation status

| Check | Status |
|---|---|
| Workspace/package structure inspected | Complete |
| Publisher source created | Complete |
| Subscriber source created | Complete |
| Python syntax check: publisher | Passed |
| Python syntax check: subscriber | Passed |
| Package metadata inspected | Complete |
| `colcon build` | Not yet run |
| ROS 2 executable verification | Pending |
| Live publisher/subscriber integration test | Pending |

A successful `py_compile` check verifies Python syntax only. It does not prove that the ROS 2 package builds or that the nodes communicate at runtime.

## Environment

The work was performed in the user's Ubuntu 24.04 ARM64 virtual machine with ROS 2 Jazzy. The package is intended to use the installed ROS 2 environment and `std_msgs`.

## Package layout

```text
Day_10_ROS2_Publisher_Subscriber/
├── README.md
└── src/
    └── robot_status_monitor/
        ├── LICENSE
        ├── package.xml
        ├── setup.cfg
        ├── setup.py
        ├── resource/
        │   └── robot_status_monitor
        └── robot_status_monitor/
            ├── __init__.py
            ├── status_publisher.py
            └── status_subscriber.py
```

## Notes

This ZIP is a source snapshot reconstructed from the files and terminal output shared in the conversation. The assistant could not directly access the Ubuntu VM filesystem. Generated test files and any unshared local changes are therefore not included. The `setup.cfg` uses the standard `ament_python` script-install locations. Compare this snapshot with the VM copy before replacing or overwriting your working directory.

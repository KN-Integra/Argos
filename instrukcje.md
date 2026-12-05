**Labels:** `software`, `ROS2`, `beginner`, `learning-task`**Estimated time:** 8–12 hours
**Difficulty:** Beginner
**ROS 2 distribution:** Humble
**Platform:** Ubuntu 22.04

## Objective

Learn the fundamental concepts of ROS 2 by creating a small robot-status management system.

- Create and build a ROS 2 workspace and Python package.
- Exchange messages using publishers and subscribers.
- Implement a service using the request-response communication model.
- Launch multiple ROS 2 nodes together.
- Organize a basic ROS 2 project using good development practices.

---

## Part 1 — ROS-01: Create a ROS 2 Workspace and Package

### Background

A ROS 2 workspace is a directory containing packages used to develop a robot application.

A typical workspace has the following structure:

```
argos_ws/
├── src/
│   └── argos_learning/
├── build/
├── install/
└── log/
```

### Tasks

1. Create a workspace named `argos_ws`.
2. Create a Python package named `argos_learning`.
3. Build the workspace using `colcon`.
4. Source the workspace.
5. Verify that ROS 2 recognizes your package.
6. Create a Python node named `robot_status_publisher`.

### Useful commands

```bash
mkdir -p ~/argos_ws/src
cd ~/argos_ws/src

ros2 pkg create --build-type ament_python argos_learning

cd ~/argos_ws
colcon build

source install/setup.bash
ros2 pkg list | grep argos_learning
```

### Acceptance criteria

- [x]  Workspace `argos_ws` exists.
- [x]  Package `argos_learning` builds successfully.
- [x]  Workspace can be sourced.
- [x]  Package appears in `ros2 pkg list`.
- [x]  Project structure is committed to GitHub.

---

## Part 2 — ROS-02: Publisher and Subscriber

### Background

ROS 2 nodes communicate using topics.

A **publisher** sends messages to a topic, while a **subscriber** receives messages from that topic.

For this exercise, you will create a simple robot-status communication system.

### Tasks

1. Create a node named `robot_status_publisher`.
2. Create a node named `robot_status_subscriber`.
3. The publisher must publish a status message every second.
4. Use the `std_msgs/msg/String` message type.
5. Publish one of the following statuses:

```
IDLE
READY
WALKING
ERROR
```

1. The subscriber must listen to the `robot_status` topic.
2. Display received messages in the terminal.

### Expected behavior

Publisher:

```
Publishing: READY
Publishing: READY
Publishing: READY
```

Subscriber:

```
Received robot status: READY
Received robot status: READY
Received robot status: READY
```

### Useful commands

```bash
ros2 topic list
ros2 topic echo /robot_status
ros2 topic info /robot_status
```

### Acceptance criteria

- [x]  Publisher node works independently.
- [x]  Subscriber node works independently.
- [x]  Publisher sends messages every second.
- [x]  Subscriber receives and displays messages.
- [x]  Topic is named `robot_status`.
- [x]  Correct message type is used.

---

## Part 3 — ROS-03: Implement a Service

### Background

Topics are useful for continuous communication, but sometimes a robot needs to receive a request and return a response.

ROS 2 services use a request-response communication model.

For example, the robot software may receive a request to enable or disable its control system.

### Tasks

1. Create a service server named `robot_enable_server`.
2. Use the standard `std_srvs/srv/SetBool` service type.
3. Name the service `set_enabled`.
4. The service must accept a Boolean request:
    - `true` — enable the software system.
    - `false` — disable the software system.
5. Return whether the operation was successful and a descriptive message.
6. Create a service client that can send enable/disable requests.
7. Display the current enabled state in the server terminal.

**Important:** This exercise only changes a software variable. It must not control real motors or hardware.

### Useful commands

```bash
ros2 service list
ros2 service type /set_enabled

ros2 service call /set_enabled std_srvs/srv/SetBool "{data: true}"

ros2 service call /set_enabled std_srvs/srv/SetBool "{data: false}"
```

### Expected behavior

```
Received request: enable
System enabled: True

Received request: disable
System enabled: False
```

### Acceptance criteria

- [x]  Service server starts successfully.
- [x]  Service uses `std_srvs/srv/SetBool`.
- [x]  Client can enable the system.
- [x]  Client can disable the system.
- [x]  Server returns an appropriate response.
- [x]  Current state is displayed in the terminal.

---

## Part 4 — ROS-04: Create a Launch File

### Background

A real robot application consists of multiple nodes. Starting each node manually is inconvenient.

ROS 2 launch files allow us to start multiple nodes with one command and configure their parameters and namespaces.

### Tasks

1. Create a launch file named `robot_bringup.launch.py`.
2. Configure it to start:
    - `robot_status_publisher`
    - `robot_status_subscriber`
    - `robot_enable_server`
3. Add a launch argument named `namespace`.
4. Apply the namespace to all three nodes.
5. Make sure the nodes use relative topic and service names so that the namespace works correctly.
6. Test the launch file with and without a namespace.

### Expected behavior

Without a namespace:

```bash
ros2 launch argos_learning robot_bringup.launch.py
```

The topic and service should be:

```
/robot_status
/set_enabled
```

With a namespace:

```bash
ros2 launch argos_learning robot_bringup.launch.py namespace:=test_robot
```

The topic and service should be:

```
/test_robot/robot_status
/test_robot/set_enabled
```

### Acceptance criteria

- [ ]  Launch file starts all three nodes.
- [ ]  Nodes start without errors.
- [ ]  Namespace argument works.
- [ ]  Topic name changes according to the namespace.
- [ ]  Service name changes according to the namespace.
- [ ]  Application can be started using one command.

---

## Final Deliverables

Submit the following in your Pull Request:

- [ ]  Complete ROS 2 workspace package source code.
- [ ]  Publisher and subscriber implementation.
- [ ]  Service server and client implementation.
- [ ]  Launch file.
- [ ]  Updated `README.md` containing installation and execution instructions.
- [ ]  Screenshots or terminal output demonstrating that all four parts work.
- [ ]  Short explanation of what you learned and any problems you encountered.

## Suggested Project Structure

```
argos_ws/
└── src/
    └── argos_learning/
        ├── argos_learning/
        │   ├── __init__.py
        │   ├── robot_status_publisher.py
        │   ├── robot_status_subscriber.py
        │   ├── robot_enable_server.py
        │   └── robot_enable_client.py
        ├── launch/
        │   └── robot_bringup.launch.py
        ├── package.xml
        ├── setup.py
        └── setup.cfg
```

## Learning Resources

1. [ROS 2 Humble — Tutorials](https://docs.ros.org/en/humble/Tutorials.html)
2. [Creating a workspace](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Creating-A-Workspace/Creating-A-Workspace.html)
3. [Writing a simple publisher and subscriber (Python)](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html)
4. [Writing a simple service and client (Python)](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html)
5. [Creating a launch file](https://docs.ros.org/en/humble/Tutorials/Intermediate/Launch/Launch-Main.html)

## Optional Challenges

After completing the required tasks:

- Add a timer that changes the robot status automatically.
- Add a parameter to configure the publishing frequency.
- Prevent the system from accepting enable requests when an error state is active.
- Add a launch argument to configure the publishing frequency.
- Run two instances of the application under different namespaces.

**Definition of Done:** All four parts work, the package builds successfully with `colcon build`, and the implementation is submitted through a Pull Request to the ARGOS repository.
Name your branches "name_surname_practise"
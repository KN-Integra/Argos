# argos_ws — ROS 2 Fundamentals (ROS-01 … ROS-04)

Rozwiązanie zadania [#26](https://github.com/KN-Integra/Argos/issues/26): mały system zarządzania statusem robota
w ROS 2 Humble (Ubuntu 22.04) — topic, serwis i launch file.

## Struktura

```
argos_ws/
└── src/
    └── argos_learning/
        ├── argos_learning/
        │   ├── robot_status_publisher.py   # ROS-02: publikuje status co 1 s
        │   ├── robot_status_subscriber.py  # ROS-02: odbiera i wypisuje status
        │   ├── robot_enable_server.py      # ROS-03: serwis set_enabled (SetBool)
        │   └── robot_enable_client.py      # ROS-03: klient true|false
        ├── launch/
        │   └── robot_bringup.launch.py     # ROS-04: 3 node'y + argument namespace
        ├── package.xml
        ├── setup.py
        └── setup.cfg
```

## Instalacja

Wymagania: Ubuntu 22.04, ROS 2 Humble (`ros-humble-desktop`), `python3-colcon-common-extensions`.

```bash
git clone https://github.com/KN-Integra/Argos.git
cd Argos/argos_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
ros2 pkg list | grep argos_learning
```

## Uruchomienie

Każdą komendę w osobnym terminalu (po `source install/setup.bash`).

**ROS-02 — publisher i subscriber**

```bash
ros2 run argos_learning robot_status_publisher
ros2 run argos_learning robot_status_subscriber
```

**ROS-03 — serwis**

```bash
ros2 run argos_learning robot_enable_server
ros2 run argos_learning robot_enable_client true
ros2 run argos_learning robot_enable_client false
# albo bez klienta:
ros2 service call /set_enabled std_srvs/srv/SetBool "{data: true}"
```

> Serwis zmienia tylko zmienną w programie — nie steruje żadnym sprzętem.

**ROS-04 — launch file**

```bash
ros2 launch argos_learning robot_bringup.launch.py                       # /robot_status, /set_enabled
ros2 launch argos_learning robot_bringup.launch.py namespace:=test_robot # /test_robot/robot_status, /test_robot/set_enabled
```

Topic i serwis mają nazwy względne (bez `/` na początku), dzięki czemu namespace z launch file'a jest do nich doklejany.

## Wyniki z terminala

### ROS-01 — pakiet widoczny w ROS 2

```
$ colcon build
Summary: 1 package finished [1.87s]

$ ros2 pkg list | grep argos_learning
argos_learning

$ colcon test --packages-select argos_learning && colcon test-result --all
Summary: 3 tests, 0 errors, 0 failures, 1 skipped
```

### ROS-02 — publisher / subscriber

```
$ ros2 run argos_learning robot_status_publisher
[INFO] [1797246407.073535365] [robot_status_publisher]: Publishing: READY
[INFO] [1797246407.974675857] [robot_status_publisher]: Publishing: READY
[INFO] [1797246408.977444016] [robot_status_publisher]: Publishing: READY

$ ros2 run argos_learning robot_status_subscriber
[INFO] [1797246407.076826305] [robot_status_subscriber]: Received robot status: READY
[INFO] [1797246407.975237991] [robot_status_subscriber]: Received robot status: READY
[INFO] [1797246408.978043209] [robot_status_subscriber]: Received robot status: READY

$ ros2 topic info /robot_status
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

### ROS-03 — serwis

```
$ ros2 service type /set_enabled
std_srvs/srv/SetBool

$ ros2 run argos_learning robot_enable_client true
[INFO] [1797246414.092622763] [robot_enable_client]: Response: success=True, message="System enabled"

$ ros2 run argos_learning robot_enable_client false
[INFO] [1797246414.787943198] [robot_enable_client]: Response: success=True, message="System disabled"
```

Terminal serwera:

```
[INFO] [1797246412.139762830] [robot_enable_server]: System enabled: False
[INFO] [1797246414.072173658] [robot_enable_server]: Received request: enable
[INFO] [1797246414.072695734] [robot_enable_server]: System enabled: True
[INFO] [1797246414.768414711] [robot_enable_server]: Received request: disable
[INFO] [1797246414.768914556] [robot_enable_server]: System enabled: False
```

### ROS-04 — launch bez namespace

```
$ ros2 launch argos_learning robot_bringup.launch.py
[INFO] [robot_status_publisher-1]: process started with pid [13444]
[INFO] [robot_status_subscriber-2]: process started with pid [13446]
[INFO] [robot_enable_server-3]: process started with pid [13448]
[robot_enable_server-3] [INFO] [1797246421.382563914] [robot_enable_server]: System enabled: False
[robot_status_publisher-1] [INFO] [1797246423.392410827] [robot_status_publisher]: Publishing: READY
[robot_status_subscriber-2] [INFO] [1797246423.393144023] [robot_status_subscriber]: Received robot status: READY

$ ros2 topic list
/parameter_events
/robot_status
/rosout

$ ros2 service list | grep set_enabled
/set_enabled
```

### ROS-04 — launch z `namespace:=test_robot`

```
$ ros2 launch argos_learning robot_bringup.launch.py namespace:=test_robot
[INFO] [robot_status_publisher-1]: process started with pid [13491]
[INFO] [robot_status_subscriber-2]: process started with pid [13493]
[INFO] [robot_enable_server-3]: process started with pid [13495]
[robot_enable_server-3] [INFO] [1797246430.287339353] [test_robot.robot_enable_server]: System enabled: False
[robot_status_publisher-1] [INFO] [1797246432.308042922] [test_robot.robot_status_publisher]: Publishing: READY
[robot_status_subscriber-2] [INFO] [1797246432.308550077] [test_robot.robot_status_subscriber]: Received robot status: READY
[robot_enable_server-3] [INFO] [1797246434.990827037] [test_robot.robot_enable_server]: Received request: enable
[robot_enable_server-3] [INFO] [1797246434.992786491] [test_robot.robot_enable_server]: System enabled: True

$ ros2 topic list
/parameter_events
/rosout
/test_robot/robot_status

$ ros2 service list | grep set_enabled
/test_robot/set_enabled

$ ros2 service call /test_robot/set_enabled std_srvs/srv/SetBool "{data: true}"
response:
std_srvs.srv.SetBool_Response(success=True, message='System enabled')
```

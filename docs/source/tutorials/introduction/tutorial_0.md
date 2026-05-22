# Getting Started
This tutorial will cover the following:
* Confirm your setup is correct
* How to edit files in container (using remote VSC in your browser)
* How to view the container's graphical shell (using local VNC in your browser)
* How to execute a python script in the container


## Confirm your setup is correct
---
TODO: git, cloned repo, docker and docker compose on PATH, container running.

::::{tab-set}

:::{tab-item} Linux
```console
$ git --version
$ docker --version
$ docker compose version
```
Expected output  
 ```console
  git version 2.50.0
  Docker version 29.5.1, build 123123123
  Docker Compose version 5.1.0
  ```
:::

:::{tab-item} windows
```console
$ git --version
$ docker --version
$ docker compose version
```
Expected output  
 ```console
  git version 2.50.0
  Docker version 29.5.1, build 123123123
  Docker Compose version 5.1.0
  ```
:::

::::


## Editing Files in the container
---
:::{note}
For instructions on using the container see:
[Using The ROS2 Demo Container](../setup/using_container.md).
:::

:::{note}
To learn more about containers see:
[Resources](../resources/docs.md#containers)

:::

The container filesystem is *ephemeral*. Only files in
/home/robot/ros2-vsc-demo/ will persist across container destruction/recreation.
If you save or edit files elsewhere in the container those changes will be lost
next time the container is destroyed or recreated![^1]

```{figure} ../../_static/images/placeholder.png
:alt: placeholder
:width: 60%
:align: center

Diagram showing container in their computer. localhost with ports annotated by 
their purpose. The container image which is used to make the container. 
Their browser connecting to the vnc.

Show this repo mounted to the container.
Show ephemeral parts of file system.
```

With the container running in bridge or host mode run the VSCodium task




## Using the Container's Graphical Shell




[^1]: A nice footnote.
# ros2-vsc-demo

# Customizing The Container Image
To add packages or otherwise make modifications to the container image which
will persist across container destruction/recreation edit the
`.container/Containerfile.local` file. Then run the `Build local ROS 2 image`
task.

The normal container commands will use the modified local container image when
creating new containers.
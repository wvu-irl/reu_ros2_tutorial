#!/bin/bash
# This is source'd by .bashrc

source /opt/ros/jazzy/setup.bash
echo "Sourced ROS jazzy"

export TERM=xterm-256color
export SHELL=/bin/bash

# Hack to make ROS_WS set for ssh sessions
# set -a && source ~/.container/container.env && set +a

alias ls='ls --color=auto'

if [[ "$(hostname)" == *robot* ]]; then
    export PS1="\[\e[1;34m\]\u@\h:\w\$ \[\e[0m\]"
else
    export PS1="\[\e[0;32m\]\u@\h:\w\$ \[\e[0m\]"
fi

# if [[ -f "${ROS_WS}/install/setup.bash" ]] then
# 	echo "Sourcing workspace..."
# 	source ${ROS_WS}/install/setup.bash
# fi

if [ -f "/opt/ros/${ROS_DISTRO}/setup.bash" ]; then
  . "/opt/ros/${ROS_DISTRO}/setup.bash"
else
    echo "Unable to source a system ros2 overlay..."
fi

# Don't need for demo.
# if [ -f "${ROS_WS}/install/setup.bash" ]; then
# 	echo "Sourcing workspace: ${ROS_WS}..."
#   . "${ROS_WS}/install/setup.bash"
# else
#     echo "Unable to source workspace ros2 overlay (check if ROS_WS is set)..."
# fi



alias p="python3"
alias s="source ${ROS_WS}/install/setup.bash"
alias m="pushd $ROS_WS && make -j14 && source ${ROS_WS}/install/setup.bash && popd"
alias mc="make clean && make -j14 && source ${ROS_WS}/install/setup.bash"
export XDG_CONFIG_HOME=~/.config
#export FASTDDS_BUILTIN_TRANSPORTS=UDPv4

#!/bin/bash

# This is run when the container starts. 
# Should be idempotent because the container may restart using same ephemeral filesystem.

echo "Running entrypoint.sh..."

# Start an SSH server
SSHD_PORT="${SSHD_PORT:-2222}"
AUTHORIZED_KEYS="${AUTHORIZED_KEYS:-/home/robot/.ssh/authorized_keys}"
RUN_SSHD="${RUN_SSHD:-1}"
SSH_USER="robot"
SSH_PASSWORD="robot"
SSHD_BIND_ADDR="${SSHD_BIND_ADDR:-0.0.0.0}"

# Install generated throwaway ssh key.
mkdir -p /home/${SSH_USER}/.ssh
cat /tmp/ros2_demo_key.pub > /home/${SSH_USER}/.ssh/authorized_keys
chown -R ${SSH_USER}:${SSH_USER} /home/${SSH_USER}/.ssh
chmod 700 /home/${SSH_USER}/.ssh
chmod 600 /home/${SSH_USER}/.ssh/authorized_keys

sudo mkdir -p /run/sshd
# Generate host keys if missing
if ! ls /etc/ssh/ssh_host_*key >/dev/null 2>&1; then
echo "[entrypoint] generating ssh host keys..."
sudo ssh-keygen -A
fi

# Set password
echo "${SSH_USER}:${SSH_PASSWORD}" | sudo chpasswd
passwd -u "${SSH_USER}" >/dev/null 2>&1 || true
echo "[entrypoint] starting sshd on container port ..."


# Start sshd in background.
echo "[entrypoint] starting sshd on :$SSHD_PORT"
sudo /usr/sbin/sshd -D -e \
-o ListenAddress="${SSHD_BIND_ADDR}" \
-p "$SSHD_PORT" \
-o MaxAuthTries=20 \
-o PasswordAuthentication=yes \
-o PermitEmptyPasswords=no &



if [[ $# -gt 0 ]]; then
  echo "[entrypoint] exec: $*"
  exec "$@"
else
  echo "[entrypoint] no CMD given; sleeping."
  exec sleep infinity
fi

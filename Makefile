COMPOSE_CMD=docker compose -f .container/compose.yml

build_container_image:
	${COMPOSE_CMD} build

up_container:
	${COMPOSE_CMD} up -d

start_container:
	${COMPOSE_CMD} start

stop_container:
	${COMPOSE_CMD} stop

destroy_container:
	${COMPOSE_CMD} rm -fs

recreate_container:
	${COMPOSE_CMD} up --force-recreate -d

shell:
	docker exec -it ros2-demo bash -lc 'source /opt/ros/jazzy/setup.bash && exec bash'

vnc:
	xdg-open "http://localhost:6081/vnc_auto.html"
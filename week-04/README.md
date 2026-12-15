# Week 04 — Containers with Docker

**Intern:** Mubashir Fayyaz · **Mentor:** M Moin Ashfaq · Digital Portal Official
**Completed:** 15 Dec 2026 · **Status:** Complete

## Day 1 — Docker installation, images, containers and nginx

**Objective:** verify a working Docker install, run the `hello-world` container, manage images and containers, then run, inspect, log and enter an nginx container.

### Tasks completed

| Task | Command | Result |
|---|---|---|
| Verified Docker install | `docker --version` | `Docker version 29.9.3, build 5457199` |
| Verified Compose | `docker compose version` | `Docker Compose version v5.7.0` |
| Confirmed daemon running | `systemctl is-active docker` | `active` |
| Confirmed group membership | `groups` | user `mubashir` is in the `docker` group |
| Ran the test container | `docker run hello-world` | `Hello from Docker!` — client reached daemon, pulled image, ran container |
| Listed all containers | `docker ps -a` | `hello-world` container `af63472710e5` shown as `Exited (0)` |
| Listed images | `docker images` | `adobe/s3mock:latest`, `hello-world:latest` |
| Ran nginx container | `docker run -d --name day1-nginx nginx:alpine` | Pulled `nginx:alpine`; `docker ps` shows container `Up`, `0.0.0.0:8080->80/tcp` |
| Stopped the container | `docker stop day1-nginx` | `docker ps -a` shows `day1-nginx` as `Exited (0)` |
| Inspected the container | `docker inspect --format='...' day1-nginx` | `Status: exited | Image: nginx:alpine | Name: /day1-nginx` |
| Opened the web page | browser → `http://localhost:8080` | `Welcome to nginx!` page served |
| Read container logs | `docker logs day1-nginx` | `nginx/1.31.11` startup plus `200` for `/` and `404` for `/favicon.ico` |
| Entered the container | `docker exec -it day1-nginx sh` | `whoami` → `root`, `hostname` → `6c831c4cead9`, `ls /usr/share/nginx/html` → `50x.html index.html` |
| Reviewed resource usage | `docker system df` | 17 images (3 active), 6 containers (1 active), 7 volumes, 42 build-cache entries |

### What I learned

- `docker run hello-world` is the quickest end-to-end check: it proves the client can reach the daemon, pull an image and start a container.
- `docker ps` only shows running containers; `docker ps -a` includes stopped ones and their exit codes.
- `-d` runs a container in the background and `-p` publishes a port, which is how `localhost:8080` reached nginx on port 80.
- `docker inspect --format` extracts single fields, so container status can be checked in scripts.
- `docker logs` reads a container's stdout/stderr, and `docker exec -it ... sh` opens a shell inside a running container without restarting it.
- `docker system df` summarises how much disk images, containers, volumes and build cache consume.

### Files

| File | Purpose |
|---|---|
| `day1/screenshots/` | Evidence 01–12, in lab order |

### Screenshots

| # | File | Shows |
|---|---|---|
| 01 | `01-docker-installation-verification.png` | `docker --version`, Compose version, daemon active, group membership |
| 02 | `02-docker-hello-world.png` | `docker run hello-world` success message |
| 03 | `03-docker-container-list.png` | `docker ps -a` with the exited `hello-world` container |
| 04 | `04-docker-image-list.png` | `docker images` |
| 05 | `05-nginx-container-running.png` | nginx container created and `Up` on port 8080 |
| 06 | `06-nginx-container-stopped.png` | `docker stop` then `docker ps -a` showing `Exited (0)` |
| 07 | `07-nginx-container-inspection.png` | `docker inspect` status, image and name |
| 08 | `08-nginx-welcome-page.png` | `Welcome to nginx!` page at `localhost:8080` |
| 09 | `09-nginx-container-logs.png` | `docker logs day1-nginx` |
| 10 | `10-docker-exec-inside-container.png` | `docker exec -it day1-nginx sh` — `whoami`, `hostname`, `ls` |
| 11 | `11-docker-resource-overview.png` | `docker system df` resource summary |
| 12 | `12-docker-containers-images-overview.png` | `docker ps`, `docker ps -a` and `docker images` overview |

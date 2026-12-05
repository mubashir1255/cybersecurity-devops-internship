#!/usr/bin/env bash
# health-check.sh — checks disk, memory, load and key services
# Author: Mubashir Fayyaz · DPO Internship Week 3

DISK_LIMIT=${DISK_LIMIT:-80}
MEM_LIMIT=${MEM_LIMIT:-80}
SERVICES=("ssh" "nginx" "vsftpd")
LOG_FILE="$HOME/health-check.log"
STATUS=0

log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

check_disk() {
  local usage
  usage=$(df / --output=pcent | tail -1 | tr -dc '0-9')
  if [ "$usage" -ge "$DISK_LIMIT" ]; then
    log "WARN  Disk usage on / is ${usage}% (limit ${DISK_LIMIT}%)"
    STATUS=1
  else
    log "OK    Disk usage on / is ${usage}%"
  fi
}

check_memory() {
  local usage
  usage=$(free | awk '/Mem:/ {printf "%d", $3/$2*100}')
  if [ "$usage" -ge "$MEM_LIMIT" ]; then
    log "WARN  Memory usage is ${usage}% (limit ${MEM_LIMIT}%)"
    STATUS=1
  else
    log "OK    Memory usage is ${usage}%"
  fi
}

check_load() {
  local load cores
  load=$(cut -d ' ' -f1 /proc/loadavg)
  cores=$(nproc)
  log "INFO  Load average (1 min): $load on $cores CPU core(s)"
}

check_uptime() {
  log "INFO  Uptime: $(uptime -p)"
}

check_services() {
  for svc in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$svc"; then
      log "OK    Service $svc is running"
    else
      log "FAIL  Service $svc is NOT running"
      STATUS=1
    fi
  done
}

log "===== Health check on $(hostname) ====="
check_disk
check_memory
check_load
check_uptime
check_services
if [ "$STATUS" -eq 0 ]; then
  log "RESULT: system healthy"
else
  log "RESULT: problems found"
fi
exit $STATUS

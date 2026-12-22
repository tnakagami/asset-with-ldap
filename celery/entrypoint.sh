#!/bin/bash

is_running=1

# Setup handler
handler(){
  echo sigterm accepted

  is_running=0
}
trap handler 1 2 3 15

# Create pid directory and log directory
readonly _WORK_DIR=/opt/app
readonly _CELERY_ROOT_DIR=/opt/home/celery
readonly _PID_DIR=${_CELERY_ROOT_DIR}/run
readonly _LOG_DIR=${_CELERY_ROOT_DIR}/log
mkdir -p ${_PID_DIR}
mkdir -p ${_LOG_DIR}

# =============
# = Main loop =
# =============
celery multi start \
       --app=config --workdir=${_WORK_DIR} \
       worker --concurrency=${NUM_CPUS} --loglevel=INFO \
       --prefetch-multiplier=${CELERY_WORKER_PREFETCH_MULTIPLIER} \
       --pidfile="${_PID_DIR}/celeryd-%n.pid" \
       --logfile="${_LOG_DIR}/celeryd-%n%I.log"
celery --app=config --workdir=${_WORK_DIR} \
       beat --detach --loglevel=INFO --schedule ${_PID_DIR}/celerybeat-schedule \
       --pidfile="${_PID_DIR}/celery-beatd.pid" \
       --logfile="${_LOG_DIR}/celery-beatd.log"

while [ ${is_running} -eq 1 ]; do
  sleep 1
done

# Finalize
{
  ls ${_PID_DIR}/celery-beatd.pid
  ls ${_PID_DIR}/celeryd-*.pid
} | while read pid_file; do
  pid=$(cat ${pid_file})
  kill ${pid}
done
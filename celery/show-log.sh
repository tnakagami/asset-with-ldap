#!/bin/bash

readonly _LOG_DIR=/opt/home/celery/log

ls ${_LOG_DIR}/celery*.log | while read log_file; do
  echo ${log_file}
  cat ${log_file}
  echo
done
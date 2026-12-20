#!/bin/bash

readonly APP_ROOT_PATH=/opt/app
readonly MANAGE_PATH=$(find ${APP_ROOT_PATH} -name "manage.py")
readonly BASE_DIR=${APP_ROOT_PATH}/stock/fixtures

echo Load industry.yaml to database.
python ${MANAGE_PATH} loaddata ${BASE_DIR}/industry.yaml

echo Load stock.yaml to database.
python ${MANAGE_PATH} loaddata ${BASE_DIR}/stock.yaml
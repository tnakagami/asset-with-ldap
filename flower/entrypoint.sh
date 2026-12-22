#!/bin/bash

# execute process by local user
exec /usr/bin/tini -e 143 -- "$@"
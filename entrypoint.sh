#!/bin/sh

set -e

# check required variables
if [ -z "$APP_NAME" ] || [ -z "$APP_TIER" ] || [ -z "$DB_PASSWORD" ]; then
    echo "Required environment variable is missing"
    exit 1
fi

# create config from environment variables
envsubst < /app/app.conf.template > /tmp/app.conf

# show config without showing password
echo "Configuration loaded"
cat /tmp/app.conf
echo "DB_PASSWORD=****"

# start application
exec gunicorn --bind 0.0.0.0:8080 app:app

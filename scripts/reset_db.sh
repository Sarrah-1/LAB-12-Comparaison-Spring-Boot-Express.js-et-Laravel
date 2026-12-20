#!/bin/sh
cd "$(dirname "$0")/.."
docker exec -i mysql_lab mysql -uroot -proot products_db < db/init.sql

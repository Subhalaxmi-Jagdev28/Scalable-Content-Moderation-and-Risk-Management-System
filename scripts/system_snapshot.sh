#!/bin/bash
mkdir -p incident_data/snapshot
uptime > incident_data/snapshot/uptime.txt
df -h > incident_data/snapshot/disk_usage.txt
free -m > incident_data/snapshot/memory.txt
echo "System snapshot captured"

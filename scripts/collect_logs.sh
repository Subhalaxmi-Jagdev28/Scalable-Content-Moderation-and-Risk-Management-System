#!/bin/bash
mkdir -p incident_data/logs
dmesg > incident_data/logs/system_logs.txt
echo "System logs collected"

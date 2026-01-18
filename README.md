# Incident Response Automation & Alert Optimization (PySpark)

## Overview
This project demonstrates an SRE-style incident response automation system using PySpark for large-scale metric analysis and alert detection.

## Features
- Distributed metric processing using PySpark
- Threshold-based incident detection
- Alert filtering to reduce noise
- Automated log and system snapshot collection
- Post-incident documentation

## Tech Stack
- PySpark
- Python
- Shell Scripting
- Linux

## How to Run
```bash
pip install -r requirements.txt
spark-submit spark/incident_detection.py

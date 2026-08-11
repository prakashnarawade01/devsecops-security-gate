#!/bin/bash

echo "Starting Security Scan..."

python3 security_scanner.py

status=$?

if [ $status -eq 0 ]; then
    echo "✅ Security Gate PASSED"
else
    echo "❌ Security Gate FAILED"
fi


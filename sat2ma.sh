#!/bin/bash

# 定义输出目录路径
OUTPUT_DIR="/mnt/d/CG/sat/output"

for model_dir in "$OUTPUT_DIR"/*; do
    if [ -d "$model_dir" ]; then
        echo "Entering $model_dir"
        for case_dir in "$model_dir"/*; do
            if [ -d "$case_dir" ]; then
                echo "Running sat2ma.py on $case_dir"
                python sat2ma.py "$case_dir"
            fi
        done
    fi
done

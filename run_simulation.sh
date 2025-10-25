#!/bin/bash
# run_simulation.sh - Execute IoT low-power gem5 simulation

echo "Starting gem5 IoT Low-Power Simulation..."
./build/ARM/gem5.opt configs/example/iot_lowpower.py
echo "Simulation complete. Check stats.txt for results."

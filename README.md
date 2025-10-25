# gem5 IoT Low-Power Processor Simulation

## Overview
This project defines and simulates a low-power IoT microprocessor architecture in gem5.
It uses a 5-stage pipeline, ARMv7-A instruction set, and includes features like DVFS, clock gating,
and power gating for energy efficiency.

## Files
- `iot_lowpower.py`: gem5 configuration script for system setup.
- `run_simulation.sh`: shell script to execute simulation.
- `README.md`: documentation.

## How to Run
```bash
cd gem5
build/ARM/gem5.opt configs/example/iot_lowpower.py
```

To simulate frequency scaling (DVFS):
```bash
build/ARM/gem5.opt configs/example/iot_lowpower.py --sys-clock=800MHz --voltage=0.85V
```

## Expected Outcome
- Simulation initializes with ARMv7-A single-core CPU.
- Cache hierarchy (L1/L2) configured as per IoT architecture.
- Output displays tick count and simulation cause.

![PULSE — SYSTEM RESOURCE MONITOR](assets/header.svg)

# PULSE

A local CLI that samples CPU, memory and disk utilization and emits JSON records. Useful for learning telemetry collection and system observability.

**Stack:** Python / psutil · **Stage:** Educational prototype · **Origin:** AI-assisted engineering lab

## Architecture

```text
Host metrics → JSON stream
```

## Quick start

```bash
git clone https://github.com/JVP11/pulse-system-monitor.git
cd pulse-system-monitor
```

```bash
python -m pip install -r requirements.txt
python pulse.py
```

## Expected behavior

Each record contains a Unix timestamp and three percentage metrics. CPU sampling blocks for 0.5 seconds, then the loop sleeps for one second.

## Constraints & validation

Stop with Ctrl+C. No network traffic, persistence or alerting. Sampling reflects the local machine. See the verification section for automated checks; full runtime validation is not recorded. Header graphics illustrate concepts, not measured outputs.

## Verification

[![Verify](https://github.com/JVP11/pulse-system-monitor/actions/workflows/verify.yml/badge.svg)](https://github.com/JVP11/pulse-system-monitor/actions/workflows/verify.yml)

Mocked CPU, memory and disk sampling.

Run locally: `python -m unittest discover -v`.

## Next steps

Add measured performance and an independently reviewed demonstration before claiming production readiness.

---

[JVP / Engineering portfolio](https://github.com/JVP11)

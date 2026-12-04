import json, os, time
import psutil

def snapshot():
    return {"timestamp": time.time(), "cpu_percent": psutil.cpu_percent(interval=0.5),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage(os.path.abspath(os.sep)).percent}

if __name__ == "__main__":
    try:
        while True:
            print(json.dumps(snapshot()), flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        pass

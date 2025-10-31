import grpc
import time
import socket
import subprocess
import monitor_pb2
import monitor_pb2_grpc
from google.protobuf import empty_pb2

SERVER_ADDRESS = "localhost:50051"

def get_metric(cmd):
    """Chạy lệnh shell và trả về kết quả float."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return float(result.stdout.strip())
    except Exception:
        return 0.0

def monitor_metrics(stub):
    hostname = socket.gethostname()
    while True:
        now = time.strftime("%Y-%m-%d %H:%M:%S")
        cpu = get_metric("top -bn1 | grep 'Cpu(s)' | awk '{print 100 - $8}'")
        ram = get_metric("free | awk '/^Mem:/ { printf(\"%.2f\", $3/$2 * 100) }'")
        stub.SendMetrics(iter([
            monitor_pb2.MonitorData(time=now, hostname=hostname, metric="CPU", value=cpu),
            monitor_pb2.MonitorData(time=now, hostname=hostname, metric="RAM", value=ram),
        ]))
        time.sleep(5)

def command_stream(stub):
    def request_gen():
        while True:
            cmd_output = subprocess.getoutput("echo client ready")
            yield monitor_pb2.CommandResponse(output=cmd_output)
            time.sleep(2)
    responses = stub.CommandStream(request_gen())
    for r in responses:
        print(f"Received command: {r.command}")
        output = subprocess.getoutput(r.command)
        print("Command result:", output)

def main():
    with grpc.insecure_channel(SERVER_ADDRESS) as channel:
        stub = monitor_pb2_grpc.MonitorServiceStub(channel)
        # chạy song song 2 thread nếu muốn
        monitor_metrics(stub)

if __name__ == "__main__":
    main()

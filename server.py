import grpc
from concurrent import futures
import time
import monitor_pb2
import monitor_pb2_grpc

class MonitorServiceServicer(monitor_pb2_grpc.MonitorServiceServicer):
    def SendMetrics(self, request_iterator, context):
        for data in request_iterator:
            print(f"[{data.time}] {data.hostname} | {data.metric}: {data.value}")
        return monitor_pb2.google_dot_protobuf_dot_empty__pb2.Empty()

    def CommandStream(self, request_iterator, context):
        for cmd_resp in request_iterator:
            print("Client response:", cmd_resp.output)
            # Gửi lệnh điều khiển xuống client
            yield monitor_pb2.CommandRequest(command="ls")  # ví dụ: gửi lệnh ls

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    monitor_pb2_grpc.add_MonitorServiceServicer_to_server(MonitorServiceServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("Server running on port 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()

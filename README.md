

## 1. install requirements
```sh
# Tạo môi trường ảo
python -m venv venv
source venv/bin/activate

# Cài đặt thư viện cần thiết
pip install "protobuf==3.20.3" "grpcio==1.48.2" "grpcio-tools==1.48.2"

# List requirements
pip freeze > requirements.txt

# compile proto file
python -m grpc_tools.protoc -I . --python_out=. --grpc_python_out=. monitor.proto

```

## 2. install requirements
```sh
```

## 3. install requirements
```sh
```

## 4. install requirements
```sh
```

## 5. install requirements
```sh
```
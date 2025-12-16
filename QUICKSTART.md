# Hướng Dẫn Nhanh - Quick Start Guide

## Bước 1: Di chuyển model file

```bash
# Windows CMD
move selfie_segmenter.tflite models\selfie_segmenter.tflite

# PowerShell
Move-Item selfie_segmenter.tflite models\selfie_segmenter.tflite
```

## Bước 2: Đặt ảnh vào thư mục data

```bash
# Copy ảnh của bạn vào thư mục data/
copy your_images\*.jpg data\
```

## Bước 3: Khởi động Spark Cluster

```bash
docker-compose up -d
```

Đợi 10-20 giây để cluster khởi động hoàn toàn.

## Bước 4: Kiểm tra Spark Web UI

Mở trình duyệt: http://localhost:8080

Bạn sẽ thấy:

- 1 Master node
- 2 Worker nodes đang hoạt động

## Bước 5: Chạy xử lý ảnh

```bash
docker-compose exec spark-master /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/spark_image_processing.py
```

## Bước 6: Xem kết quả

Ảnh đã xử lý nằm trong thư mục `output/`

## Bước 7: Dừng cluster

```bash
docker-compose down
```

---

## Troubleshooting

### Lỗi "Cannot connect to Docker daemon"

→ Khởi động Docker Desktop

### Lỗi "Port already in use"

→ Đổi port trong docker-compose.yml hoặc kill process đang dùng port

### Lỗi "Model not found"

→ Kiểm tra file selfie_segmenter.tflite có trong thư mục models/ chưa

---

## Commands Hữu Ích

```bash
# Xem logs
docker-compose logs -f

# Xem logs của master
docker-compose logs spark-master

# Restart cluster
docker-compose restart

# Xóa tất cả containers và volumes
docker-compose down -v

# Vào shell của master
docker-compose exec spark-master bash
```

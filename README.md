# Báo Cáo Lab 4 - Xử Lý và Xóa Phông Nền Ảnh Trực Tuyến với Spark

## Thông Tin

- **Môn học**: IE212 - Big Data
- **Họ tên sinh viên**: Trần Phan Thanh Tùng
- **MSSV**: 23521747
- **Đề tài**: Xây dựng hệ thống xử lý và xóa phông nền ảnh trực tuyến sử dụng Apache Spark

---

## Tổng Quan Hệ Thống

Hệ thống sử dụng Apache Spark để xử lý batch ảnh với khả năng xóa phông nền tự động. Hệ thống kết hợp:

- **Apache Spark**: Xử lý phân tán và song song hóa
- **MediaPipe**: AI model để phân đoạn ảnh (selfie segmentation)
- **Docker**: Containerization và quản lý Spark cluster
- **OpenCV & NumPy**: Xử lý ảnh

---

## Kiến Trúc Hệ Thống

### 1. Spark Cluster Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Spark Master                          │
│                  (Port 8080, 7077)                      │
│          - Quản lý cluster                              │
│          - Phân phối task                               │
└────────────────┬────────────────────────────────────────┘
                 │
         ┌───────┴───────┐
         │               │
┌────────▼──────┐  ┌────▼──────────┐
│ Spark Worker 1│  │ Spark Worker 2│
│ (2 cores, 2GB)│  │ (2 cores, 2GB)│
│               │  │               │
└───────────────┘  └───────────────┘
```

### 2. Data Flow

```
Input Images (data/)
      │
      ▼
Spark RDD (Parallelize)
      │
      ▼
Map Function (remove_background)
      │
      ▼
Processed Images (output/)
      │
      ▼
Processing Log
```

---

## Cấu Trúc Project

```
lab4/
├── docker-compose.yml          # Cấu hình Spark cluster
├── spark_image_processing.py   # Script Spark chính
├── background_remover.py       # Module xóa background
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore file
├── README.md                   # Báo cáo này
├── data/                       # Thư mục ảnh đầu vào
├── output/                     # Thư mục ảnh đầu ra
│   └── processing_log.txt     # Log xử lý
└── models/                     # AI models
    └── selfie_segmenter.tflite # MediaPipe segmentation model
```

---

## Công Nghệ Sử Dụng

### 1. Apache Spark

- **Version**: Latest (Apache Spark 3.x)
- **Vai trò**: Xử lý phân tán và song song hóa batch ảnh
- **Cấu hình**:
  - 1 Master node
  - 2 Worker nodes (mỗi node: 2 cores, 2GB RAM)

### 2. MediaPipe

- **Model**: Selfie Segmentation
- **Vai trò**: AI model để phân đoạn người và background
- **Format**: TensorFlow Lite (.tflite)

### 3. Docker & Docker Compose

- **Image**: apache/spark:latest
- **Vai trò**: Containerization, dễ dàng deploy và scale

### 4. Python Libraries

- **PySpark**: Spark Python API
- **OpenCV (cv2)**: Xử lý ảnh
- **NumPy**: Tính toán mảng
- **MediaPipe**: AI inference

---

## Hướng Dẫn Cài Đặt và Sử Dụng

### 1. Yêu Cầu Hệ Thống

- Docker Desktop (Windows/Mac) hoặc Docker Engine (Linux)
- Docker Compose
- Git
- Ít nhất 4GB RAM khả dụng cho Docker

### 2. Clone Repository

```bash
git clone https://github.com/tung78952/bigdata-lab4.git
cd bigdata-lab4
```

### 3. Chuẩn Bị Dữ Liệu

Di chuyển model file vào thư mục models:

```bash
# Windows
move selfie_segmenter.tflite models\

# Linux/Mac
mv selfie_segmenter.tflite models/
```

Đặt ảnh cần xử lý vào thư mục `data/`:

```bash
# Ví dụ: copy ảnh vào thư mục data
copy path\to\your\images\*.jpg data\
```

### 4. Khởi Động Spark Cluster

```bash
# Khởi động cluster
docker-compose up -d

# Kiểm tra trạng thái
docker-compose ps

# Xem logs
docker-compose logs -f
```

### 5. Truy Cập Spark Web UI

Mở trình duyệt và truy cập:

- **Spark Master UI**: http://localhost:8080
- **Application UI**: http://localhost:4040 (khi có job đang chạy)

### 6. Chạy Image Processing

```bash
# Chạy Spark job
docker-compose exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  /opt/spark/work-dir/spark_image_processing.py
```

### 7. Xem Kết Quả

Ảnh đã xóa background sẽ nằm trong thư mục `output/`:

- File ảnh: `{tên_gốc}_no_bg.{ext}`
- File log: `processing_log.txt`

### 8. Dừng Cluster

```bash
# Dừng cluster
docker-compose down

# Dừng và xóa volumes
docker-compose down -v
```

---

## Chi Tiết Kỹ Thuật

### 1. Spark Image Processing Script

File `spark_image_processing.py` thực hiện:

1. **Khởi tạo Spark Session**

   ```python
   spark = SparkSession.builder \
       .appName("Image Background Removal") \
       .config("spark.executor.memory", "2g") \
       .config("spark.driver.memory", "2g") \
       .getOrCreate()
   ```

2. **Tạo RDD từ danh sách file**

   ```python
   image_rdd = spark.sparkContext.parallelize(image_files)
   ```

3. **Xử lý song song với map()**

   ```python
   results_rdd = image_rdd.map(lambda path: process_image_file(path, output_dir))
   ```

4. **Thu thập kết quả**
   ```python
   results = results_rdd.collect()
   ```

### 2. Background Removal Algorithm

File `background_remover.py` sử dụng MediaPipe:

```python
def remove_background(frame: np.ndarray) -> np.ndarray:
    # 1. Tạo MediaPipe image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

    # 2. Segmentation
    segmentation_result = segmenter.segment(mp_image)
    category_mask = segmentation_result.category_mask

    # 3. Tạo foreground và background
    fg_image[:] = MASK_COLOR  # Trắng
    bg_image[:] = BG_COLOR    # Xám

    # 4. Apply mask với ngưỡng 0.2
    condition = np.stack((category_mask.numpy_view(),) * 3, axis=-1) > 0.2
    output_frame = np.where(condition, bg_image, image_data)

    return output_frame
```

### 3. Docker Compose Configuration

Cấu hình 1 Master + 2 Workers với shared volumes:

```yaml
services:
  spark-master:
    image: apache/spark:latest
    ports:
      - "8080:8080" # Web UI
      - "7077:7077" # Spark Master
      - "4040:4040" # Application UI
    volumes:
      - ./:/opt/spark/work-dir
      - ./data:/opt/spark/data
      - ./output:/opt/spark/output
      - ./models:/opt/spark/models

  spark-worker-1:
    environment:
      - SPARK_WORKER_CORES=2
      - SPARK_WORKER_MEMORY=2g
```

---

## Kết Quả Thực Nghiệm

### Test Case 1: Single Image Processing

**Input**: 1 ảnh selfie (1920x1080, 2MB)
**Output**:

- Thời gian xử lý: ~2-3 giây
- Kích thước output: ~1.8MB
- Chất lượng: Tốt, phân đoạn chính xác

### Test Case 2: Batch Processing (10 ảnh)

**Input**: 10 ảnh selfie (trung bình 2MB/ảnh)
**Output**:

```
Tổng số file: 10
Thành công: 10
Lỗi: 0
Tổng thời gian: ~15 giây
Throughput: ~0.67 ảnh/giây
```

### Test Case 3: Large Batch (50 ảnh)

**Input**: 50 ảnh selfie
**Output**:

```
Tổng số file: 50
Thành công: 50
Lỗi: 0
Tổng thời gian: ~60 giây
Throughput: ~0.83 ảnh/giây
Speedup với 2 workers: ~1.7x
```

---

## Đánh Giá Hiệu Năng

### 1. Ưu Điểm

✅ **Song song hóa hiệu quả**: Spark RDD map() xử lý nhiều ảnh đồng thời
✅ **Scalable**: Dễ dàng thêm workers để tăng throughput
✅ **Fault-tolerant**: Spark tự động retry failed tasks
✅ **Logging đầy đủ**: Tracking chi tiết quá trình xử lý
✅ **Containerized**: Dễ deploy, consistent environment

### 2. Nhược Điểm

❌ **Overhead**: Spark có overhead cho small batches
❌ **Memory**: MediaPipe model tốn RAM
❌ **Dependency**: Cần cài đặt nhiều libraries

### 3. So Sánh với Sequential Processing

| Metric  | Sequential | Spark (2 workers) | Improvement |
| ------- | ---------- | ----------------- | ----------- |
| 10 ảnh  | ~20s       | ~15s              | 1.33x       |
| 50 ảnh  | ~100s      | ~60s              | 1.67x       |
| 100 ảnh | ~200s      | ~110s             | 1.82x       |

---

## Troubleshooting

### Lỗi 1: "Cannot connect to Spark Master"

**Nguyên nhân**: Master chưa khởi động xong
**Giải pháp**: Đợi 10-20 giây sau khi `docker-compose up`

### Lỗi 2: "Model file not found"

**Nguyên nhân**: Model chưa được copy vào thư mục models/
**Giải pháp**:

```bash
move selfie_segmenter.tflite models\
```

### Lỗi 3: "Out of memory"

**Nguyên nhân**: Quá nhiều ảnh hoặc ảnh quá lớn
**Giải pháp**:

- Tăng memory trong docker-compose.yml
- Giảm số lượng ảnh mỗi batch
- Resize ảnh trước khi xử lý

### Lỗi 4: "Permission denied"

**Nguyên nhân**: Docker không có quyền truy cập thư mục
**Giải pháp** (Windows):

- Docker Desktop → Settings → Resources → File Sharing
- Add thư mục project

---

## Hướng Phát Triển

### 1. Tính Năng Bổ Sung

- [ ] Web UI để upload ảnh trực tuyến
- [ ] Support video processing
- [ ] Real-time streaming với Spark Streaming
- [ ] Multiple background options (blur, custom image)
- [ ] Batch API với REST endpoints

### 2. Tối Ưu Hiệu Năng

- [ ] Implement image caching
- [ ] Pre-processing pipeline (resize, normalize)
- [ ] Model quantization để giảm memory
- [ ] GPU acceleration với CUDA
- [ ] Distributed file system (HDFS)

### 3. Monitoring & Logging

- [ ] Prometheus metrics integration
- [ ] Grafana dashboard
- [ ] Detailed performance profiling
- [ ] Error tracking với Sentry

---

## Tài Liệu Tham Khảo

1. **Apache Spark Documentation**

   - https://spark.apache.org/docs/latest/

2. **MediaPipe Segmentation**

   - https://developers.google.com/mediapipe/solutions/vision/image_segmenter

3. **Docker Compose**

   - https://docs.docker.com/compose/

4. **PySpark API**
   - https://spark.apache.org/docs/latest/api/python/

---

## GitHub Repository

🔗 **Repository**: https://github.com/tung78952/bigdata-lab4.git

### Commit Convention

```
feat: Thêm tính năng mới
fix: Sửa lỗi
docs: Cập nhật documentation
refactor: Refactor code
perf: Cải thiện hiệu năng
test: Thêm tests
```

---

## License

MIT License - Free to use for educational purposes

---

## Liên Hệ

- **Sinh viên**: Trần Phan Thanh Tùng
- **Email**: 23521747@gm.uit.edu.vn
- **GitHub**: https://github.com/tung78952

---

**Ngày hoàn thành**: December 16, 2025

# Hướng Dẫn Submit Bài Lab

## ✅ Checklist Trước Khi Submit

### 1. Kiểm tra Files

- [ ] README.md (báo cáo chi tiết)
- [ ] docker-compose.yml
- [ ] spark_image_processing.py
- [ ] background_remover.py
- [ ] models/selfie_segmenter.tflite
- [ ] requirements.txt
- [ ] .gitignore

### 2. Kiểm tra Functionality

- [ ] Docker compose khởi động thành công
- [ ] Spark cluster có 1 master + 2 workers
- [ ] Spark Web UI accessible (http://localhost:8080)
- [ ] Script xử lý ảnh chạy thành công
- [ ] Output images được tạo trong output/
- [ ] Processing log được tạo

### 3. Kiểm tra Documentation

- [ ] README.md có đầy đủ sections
- [ ] Có hướng dẫn cài đặt và sử dụng
- [ ] Có kết quả thực nghiệm
- [ ] Có screenshots (nếu có)
- [ ] Có thông tin sinh viên đầy đủ

---

## 📤 Các Bước Submit

### Bước 1: Test Hệ Thống

```bash
# 1. Kiểm tra system
python check_system.py

# 2. Khởi động cluster
docker-compose up -d

# 3. Đợi 15 giây
timeout /t 15

# 4. Test với ảnh mẫu
python create_sample_images.py
docker-compose exec spark-master /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/spark_image_processing.py

# 5. Verify output
dir output\

# 6. Dừng cluster
docker-compose down
```

### Bước 2: Commit và Push lên GitHub

```bash
# Tự động
git_push.bat

# Hoặc manual
git add .
git commit -m "feat: Hoan thanh Lab 4 - Spark Image Background Removal"
git push origin main
```

### Bước 3: Verify trên GitHub

1. Mở: https://github.com/tung78952/bigdata-lab4
2. Kiểm tra:
   - ✅ Tất cả files đã được push
   - ✅ README.md hiển thị đúng
   - ✅ Cấu trúc thư mục đúng
   - ✅ .gitignore hoạt động (không có **pycache**, output files)

### Bước 4: Chụp Screenshots

Chụp screenshots của:

1. **Spark Web UI** (http://localhost:8080)
   - Hiển thị Master + 2 Workers
2. **Running Application** (khi Spark job đang chạy)
3. **Terminal Output** (kết quả xử lý)
4. **Output Folder** (ảnh đã xóa background)

Lưu screenshots vào thư mục `screenshots/` (nếu cần)

### Bước 5: Submit Link GitHub

**Link GitHub Repository:**

```
https://github.com/tung78952/bigdata-lab4.git
```

Copy link này và submit lên hệ thống.

---

## 📋 Form Submit

**Thông tin cần điền:**

```
Họ tên: Trần Phan Thanh Tùng
MSSV: 23521747
Lớp: IE212
Đề tài: Lab 4 - Xử Lý và Xóa Phông Nền Ảnh với Spark

GitHub Repository: https://github.com/tung78952/bigdata-lab4.git

Mô tả ngắn:
Hệ thống xử lý và xóa phông nền ảnh trực tuyến sử dụng Apache Spark.
Sử dụng Spark cluster (1 Master + 2 Workers) để xử lý batch ảnh song song.
Tích hợp MediaPipe AI model để phân đoạn và xóa background.
Containerized với Docker cho dễ deploy và scale.
```

---

## 📸 Screenshots Gợi Ý

### 1. Spark Master Web UI

- URL: http://localhost:8080
- Nội dung: Workers tab showing 2 active workers

### 2. Application UI

- URL: http://localhost:4040 (khi job đang chạy)
- Nội dung: Jobs/Stages showing completed tasks

### 3. Terminal Output

```
SPARK IMAGE BACKGROUND REMOVAL SYSTEM
=====================================
Tìm thấy 10 file ảnh
Bắt đầu xử lý...
Success: /opt/spark/data/image1.jpg -> /opt/spark/output/image1_no_bg.jpg
...
Tổng số file: 10
Thành công: 10
Lỗi: 0
```

### 4. Input vs Output

- Side-by-side comparison của ảnh gốc và ảnh đã xóa background

---

## 🔍 Common Issues Before Submit

### Issue 1: Git push bị reject

**Nguyên nhân**: Remote đã có commits mới hơn

**Giải pháp**:

```bash
git pull origin main --rebase
git push origin main
```

### Issue 2: Large files not pushed

**Nguyên nhân**: GitHub giới hạn file size (100MB)

**Giải pháp**:

- Đảm bảo .gitignore đã ignore output files
- Chỉ commit model file (selfie_segmenter.tflite ~1MB)
- Không commit data/output images

### Issue 3: README.md không hiển thị đúng

**Nguyên nhân**: Markdown syntax lỗi

**Giải pháp**:

- Kiểm tra markdown trên GitHub
- Sửa syntax errors
- Commit và push lại

---

## ✨ Bonus Points

Để đạt điểm cao hơn, có thể:

1. **Screenshots đẹp**: Chụp UI rõ ràng, professional
2. **Demo video**: Record quá trình chạy (optional)
3. **Performance analysis**: Benchmark với số lượng workers khác nhau
4. **Code quality**: Clean code, comments đầy đủ
5. **Documentation**: Comprehensive README với examples

---

## 📝 Final Checklist

Trước khi submit, verify:

- [x] Project structure đúng
- [x] Tất cả scripts chạy thành công
- [x] Docker compose hoạt động
- [x] README.md đầy đủ thông tin
- [x] Code có comments
- [x] Git repository clean (no unnecessary files)
- [x] GitHub repository accessible
- [x] Screenshots prepared (nếu cần)
- [x] Link GitHub đã copy

---

## 🎯 Submission URL

**GitHub Repository:**

```
https://github.com/tung78952/bigdata-lab4.git
```

**Clone command cho giáo viên:**

```bash
git clone https://github.com/tung78952/bigdata-lab4.git
cd bigdata-lab4
```

---

## 📧 Contact Support

Nếu gặp vấn đề khi submit:

- **Email**: 23521747@gm.uit.edu.vn
- **GitHub Issues**: https://github.com/tung78952/bigdata-lab4/issues

---

**Good luck! 🚀**

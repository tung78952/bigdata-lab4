# 📚 INDEX - Danh Mục Tài Liệu Project

## 🎯 Mục Đích

Danh mục tổng hợp tất cả tài liệu và file trong project để dễ dàng tìm kiếm.

---

## 📖 DOCUMENTATION (Tài Liệu)

### Báo Cáo Chính

1. **[README.md](README.md)** ⭐⭐⭐⭐⭐
   - Báo cáo chi tiết đầy đủ
   - Kiến trúc hệ thống
   - Hướng dẫn cài đặt và sử dụng
   - Kết quả thực nghiệm
   - Đánh giá hiệu năng

### Hướng Dẫn

2. **[QUICKSTART.md](QUICKSTART.md)** ⭐⭐⭐⭐

   - Hướng dẫn nhanh 7 bước
   - Troubleshooting cơ bản
   - Commands hữu ích

3. **[GIT_GUIDE.md](GIT_GUIDE.md)** ⭐⭐⭐

   - Hướng dẫn Git chi tiết
   - Các lệnh Git thường dùng
   - Troubleshooting Git

4. **[SUBMISSION_GUIDE.md](SUBMISSION_GUIDE.md)** ⭐⭐⭐
   - Checklist trước khi submit
   - Các bước submit
   - Screenshots gợi ý

### Tổng Quan

5. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** ⭐⭐⭐⭐

   - Tóm tắt project
   - Cấu trúc files
   - Workflow xử lý
   - Key features

6. **[INDEX.md](INDEX.md)** ⭐⭐
   - File này - Danh mục tổng hợp

---

## 💻 SOURCE CODE (Mã Nguồn)

### Core Scripts

7. **[spark_image_processing.py](spark_image_processing.py)** ⭐⭐⭐⭐⭐

   - Script Spark chính
   - Xử lý batch ảnh với RDD
   - Map-Reduce processing
   - Logging và reporting

8. **[background_remover.py](background_remover.py)** ⭐⭐⭐⭐⭐
   - Module xóa background
   - Sử dụng MediaPipe AI model
   - Segmentation algorithm

### Utility Scripts

9. **[check_system.py](check_system.py)** ⭐⭐⭐

   - Kiểm tra hệ thống trước khi chạy
   - Verify files, directories, Docker
   - Count input images

10. **[create_sample_images.py](create_sample_images.py)** ⭐⭐
    - Tạo ảnh mẫu để test
    - Generate sample và person-like images

---

## 🐳 DOCKER CONFIGURATION

11. **[docker-compose.yml](docker-compose.yml)** ⭐⭐⭐⭐⭐

    - Cấu hình Spark cluster
    - 1 Master + 2 Workers
    - Sử dụng Apache Spark image có sẵn

12. **[docker-compose-custom.yml](docker-compose-custom.yml)** ⭐⭐⭐

    - Alternative: Build custom image
    - Dependencies cài sẵn

13. **[Dockerfile](Dockerfile)** ⭐⭐⭐
    - Custom Spark image
    - Pre-installed: OpenCV, MediaPipe, NumPy

---

## 🔧 BATCH SCRIPTS (Windows)

14. **[run.bat](run.bat)** ⭐⭐⭐⭐

    - Menu tương tác
    - 8 options: start, run, stop, logs, etc.
    - User-friendly

15. **[git_push.bat](git_push.bat)** ⭐⭐⭐

    - Tự động commit và push
    - Setup Git config
    - Handle remote

16. **[test_complete.bat](test_complete.bat)** ⭐⭐⭐
    - Test script hoàn chỉnh
    - 7 bước: check → create → start → run → results
    - Automated workflow

---

## ⚙️ CONFIGURATION FILES

17. **[requirements.txt](requirements.txt)** ⭐⭐⭐⭐

    - Python dependencies
    - PySpark, OpenCV, MediaPipe, NumPy

18. **[.gitignore](.gitignore)** ⭐⭐⭐⭐
    - Git ignore rules
    - Ignore: **pycache**, output files, OS files

---

## 📁 DIRECTORIES

19. **data/**

    - Input images folder
    - Supported: jpg, jpeg, png, bmp
    - `.gitkeep` để giữ folder trong Git

20. **output/**

    - Output images folder
    - Processed images: `{name}_no_bg.{ext}`
    - Processing log: `processing_log.txt`

21. **models/**
    - AI models folder
    - Contains: `selfie_segmenter.tflite` (MediaPipe model)

---

## 🎯 QUICK NAVIGATION

### Cho Người Mới Bắt Đầu

1. Đọc [QUICKSTART.md](QUICKSTART.md)
2. Chạy `run.bat` → Chọn option từ menu

### Cho Developers

1. Đọc [README.md](README.md) - Hiểu kiến trúc
2. Xem [spark_image_processing.py](spark_image_processing.py) - Code chính
3. Xem [background_remover.py](background_remover.py) - AI module

### Cho Giáo Viên/Review

1. [README.md](README.md) - Báo cáo chính
2. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Tóm tắt
3. [spark_image_processing.py](spark_image_processing.py) - Code review

### Khi Gặp Vấn Đề

1. [QUICKSTART.md](QUICKSTART.md) - Troubleshooting section
2. [check_system.py](check_system.py) - Chạy để check hệ thống
3. [GIT_GUIDE.md](GIT_GUIDE.md) - Git issues

### Trước Khi Submit

1. [SUBMISSION_GUIDE.md](SUBMISSION_GUIDE.md) - Checklist đầy đủ
2. [test_complete.bat](test_complete.bat) - Test toàn bộ hệ thống
3. [git_push.bat](git_push.bat) - Push lên GitHub

---

## 📊 FILE STATISTICS

| Category       | Files  | Total Lines |
| -------------- | ------ | ----------- |
| Documentation  | 6      | ~2,000      |
| Python Scripts | 4      | ~600        |
| Docker Config  | 3      | ~150        |
| Batch Scripts  | 3      | ~300        |
| Config Files   | 2      | ~50         |
| **TOTAL**      | **18** | **~3,100**  |

---

## 🔗 EXTERNAL LINKS

- **GitHub Repository**: https://github.com/tung78952/bigdata-lab4.git
- **Spark Docs**: https://spark.apache.org/docs/latest/
- **MediaPipe**: https://developers.google.com/mediapipe
- **Docker Docs**: https://docs.docker.com/

---

## 📞 SUPPORT

Nếu bạn cần giúp đỡ với bất kỳ file nào:

1. Mở file và đọc comments
2. Check QUICKSTART.md cho troubleshooting
3. Run `check_system.py` để diagnose
4. Contact: 23521747@gm.uit.edu.vn

---

## 🎓 LEARNING PATH

### Beginner

```
1. QUICKSTART.md → Hiểu cách chạy
2. run.bat → Practice với menu
3. README.md (Sections: Cài đặt, Sử dụng)
```

### Intermediate

```
1. README.md (Sections: Kiến trúc, Chi tiết kỹ thuật)
2. spark_image_processing.py → Hiểu Spark code
3. background_remover.py → Hiểu AI processing
```

### Advanced

```
1. README.md (Full) → Deep understanding
2. docker-compose.yml → Cluster configuration
3. Modify code → Add features
4. PROJECT_SUMMARY.md → Performance optimization ideas
```

---

## ✅ COMPLETION CHECKLIST

- [x] Tất cả documentation files
- [x] Core processing scripts
- [x] Docker configuration
- [x] Utility scripts
- [x] Helper batch files
- [x] Configuration files
- [x] Directory structure
- [x] Git setup
- [x] Testing scripts
- [x] Comprehensive guides

---

**Project Status**: ✅ COMPLETE AND READY FOR SUBMISSION

**Last Updated**: December 16, 2025

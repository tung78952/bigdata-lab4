"""
Script kiểm tra hệ thống trước khi chạy
"""

import os
import sys


def check_file_exists(filepath, description):
    """Kiểm tra file có tồn tại không"""
    exists = os.path.exists(filepath)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {filepath}")
    return exists


def check_directory_exists(dirpath, description):
    """Kiểm tra thư mục có tồn tại không"""
    exists = os.path.isdir(dirpath)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {dirpath}")
    return exists


def check_docker_running():
    """Kiểm tra Docker có đang chạy không"""
    try:
        import subprocess
        result = subprocess.run(['docker', 'ps'], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        running = result.returncode == 0
        status = "✓" if running else "✗"
        print(f"{status} Docker daemon đang chạy")
        return running
    except Exception as e:
        print(f"✗ Không thể kết nối Docker: {e}")
        return False


def count_images_in_data():
    """Đếm số lượng ảnh trong thư mục data"""
    data_dir = "data"
    if not os.path.exists(data_dir):
        return 0
    
    extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    count = 0
    for file in os.listdir(data_dir):
        if any(file.lower().endswith(ext) for ext in extensions):
            count += 1
    
    return count


def main():
    print("=" * 80)
    print("KIỂM TRA HỆ THỐNG - System Check")
    print("=" * 80)
    print()
    
    all_ok = True
    
    # Kiểm tra files quan trọng
    print("1. Kiểm tra Files:")
    all_ok &= check_file_exists("docker-compose.yml", "Docker Compose config")
    all_ok &= check_file_exists("spark_image_processing.py", "Spark processing script")
    all_ok &= check_file_exists("background_remover.py", "Background remover module")
    all_ok &= check_file_exists("requirements.txt", "Requirements file")
    
    model_exists = check_file_exists("models/selfie_segmenter.tflite", "Model file")
    if not model_exists:
        print("  ⚠ Model file chưa được di chuyển vào thư mục models/")
        print("  → Chạy: move selfie_segmenter.tflite models\\")
        all_ok = False
    
    print()
    
    # Kiểm tra thư mục
    print("2. Kiểm tra Thư mục:")
    check_directory_exists("data", "Input directory")
    check_directory_exists("output", "Output directory")
    check_directory_exists("models", "Models directory")
    print()
    
    # Kiểm tra ảnh input
    print("3. Kiểm tra Input:")
    image_count = count_images_in_data()
    if image_count > 0:
        print(f"✓ Tìm thấy {image_count} file ảnh trong thư mục data/")
    else:
        print(f"⚠ Không tìm thấy file ảnh trong thư mục data/")
        print("  → Copy ảnh của bạn vào thư mục data/")
    print()
    
    # Kiểm tra Docker
    print("4. Kiểm tra Docker:")
    docker_ok = check_docker_running()
    if not docker_ok:
        print("  ⚠ Vui lòng khởi động Docker Desktop")
        all_ok = False
    print()
    
    # Kiểm tra Python packages (optional)
    print("5. Kiểm tra Python Packages (local):")
    packages = ['cv2', 'numpy', 'mediapipe']
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"✓ {pkg} installed")
        except ImportError:
            print(f"⚠ {pkg} not installed (ok nếu chạy trong Docker)")
    
    print()
    print("=" * 80)
    
    if all_ok and image_count > 0:
        print("✓ HỆ THỐNG SẴN SÀNG!")
        print()
        print("Các bước tiếp theo:")
        print("1. Khởi động cluster: docker-compose up -d")
        print("2. Chờ 15 giây")
        print("3. Chạy xử lý: docker-compose exec spark-master ...")
        return 0
    else:
        print("✗ CẦN KHẮC PHỤC MỘT SỐ VẤN ĐỀ")
        print()
        print("Vui lòng xem hướng dẫn trong QUICKSTART.md")
        return 1
    
    print("=" * 80)


if __name__ == "__main__":
    sys.exit(main())

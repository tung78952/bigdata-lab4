"""
Spark Image Background Removal System
Xử lý và xóa phông nền ảnh trực tuyến sử dụng Apache Spark
"""

import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, udf
from pyspark.sql.types import StringType, BinaryType
import cv2
import numpy as np
from datetime import datetime
import base64

# Import background removal function
from background_remover import remove_background


def process_image_file(image_path, output_dir):
    """
    Xử lý một file ảnh và lưu kết quả
    """
    try:
        # Đọc ảnh
        img = cv2.imread(image_path)
        if img is None:
            return f"Error: Cannot read {image_path}"
        
        # Chuyển từ BGR sang RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Xóa background
        output_img = remove_background(img_rgb)
        
        # Chuyển lại sang BGR để lưu
        output_img_bgr = cv2.cvtColor(output_img, cv2.COLOR_RGB2BGR)
        
        # Tạo tên file output
        filename = os.path.basename(image_path)
        name, ext = os.path.splitext(filename)
        output_path = os.path.join(output_dir, f"{name}_no_bg{ext}")
        
        # Lưu ảnh
        cv2.imwrite(output_path, output_img_bgr)
        
        return f"Success: {image_path} -> {output_path}"
    except Exception as e:
        return f"Error processing {image_path}: {str(e)}"


def main():
    """
    Main function - Khởi tạo Spark session và xử lý ảnh
    """
    # Tạo Spark Session
    spark = SparkSession.builder \
        .appName("Image Background Removal") \
        .config("spark.executor.memory", "2g") \
        .config("spark.driver.memory", "2g") \
        .config("spark.executor.cores", "2") \
        .getOrCreate()
    
    print("=" * 80)
    print("SPARK IMAGE BACKGROUND REMOVAL SYSTEM")
    print("=" * 80)
    print(f"Spark Version: {spark.version}")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Đường dẫn thư mục
    input_dir = "/opt/spark/data"
    output_dir = "/opt/spark/output"
    
    # Tạo thư mục output nếu chưa có
    os.makedirs(output_dir, exist_ok=True)
    
    # Lấy danh sách file ảnh
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    image_files = []
    
    if os.path.exists(input_dir):
        for file in os.listdir(input_dir):
            if any(file.lower().endswith(ext) for ext in image_extensions):
                image_files.append(os.path.join(input_dir, file))
    
    if not image_files:
        print(f"Không tìm thấy file ảnh trong {input_dir}")
        print(f"Hỗ trợ các định dạng: {', '.join(image_extensions)}")
        spark.stop()
        return
    
    print(f"\nTìm thấy {len(image_files)} file ảnh")
    print("Danh sách file:")
    for idx, file in enumerate(image_files, 1):
        print(f"  {idx}. {os.path.basename(file)}")
    print("-" * 80)
    
    # Tạo RDD từ danh sách file
    image_rdd = spark.sparkContext.parallelize(image_files)
    
    # Xử lý ảnh với map
    print("\nBắt đầu xử lý ảnh với Spark...")
    results_rdd = image_rdd.map(lambda path: process_image_file(path, output_dir))
    
    # Thu thập kết quả
    results = results_rdd.collect()
    
    # In kết quả
    print("\n" + "=" * 80)
    print("KẾT QUẢ XỬ LÝ")
    print("=" * 80)
    
    success_count = 0
    error_count = 0
    
    for result in results:
        print(result)
        if result.startswith("Success"):
            success_count += 1
        else:
            error_count += 1
    
    print("\n" + "-" * 80)
    print(f"Tổng số file: {len(image_files)}")
    print(f"Thành công: {success_count}")
    print(f"Lỗi: {error_count}")
    print(f"Thư mục output: {output_dir}")
    print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Lưu kết quả vào file log
    log_path = os.path.join(output_dir, "processing_log.txt")
    with open(log_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("SPARK IMAGE BACKGROUND REMOVAL - PROCESSING LOG\n")
        f.write("=" * 80 + "\n")
        f.write(f"Thời gian: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Tổng số file: {len(image_files)}\n")
        f.write(f"Thành công: {success_count}\n")
        f.write(f"Lỗi: {error_count}\n")
        f.write("\nChi tiết:\n")
        f.write("-" * 80 + "\n")
        for result in results:
            f.write(result + "\n")
    
    print(f"\nĐã lưu log tại: {log_path}")
    
    # Dừng Spark session
    spark.stop()
    print("\nHoàn thành!")


if __name__ == "__main__":
    main()

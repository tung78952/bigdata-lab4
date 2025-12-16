"""
Demo script - Tạo ảnh mẫu để test hệ thống
"""

import cv2
import numpy as np
import os


def create_sample_image(filename, width=800, height=600):
    """Tạo ảnh mẫu với gradient màu"""
    # Tạo ảnh gradient
    img = np.zeros((height, width, 3), dtype=np.uint8)
    
    for y in range(height):
        for x in range(width):
            img[y, x] = [
                int(255 * x / width),  # Red
                int(255 * y / height),  # Green
                128  # Blue
            ]
    
    # Thêm text
    font = cv2.FONT_HERSHEY_SIMPLEX
    text = "Sample Image"
    text_size = cv2.getTextSize(text, font, 2, 3)[0]
    text_x = (width - text_size[0]) // 2
    text_y = (height + text_size[1]) // 2
    
    cv2.putText(img, text, (text_x, text_y), font, 2, (255, 255, 255), 3)
    
    # Vẽ vòng tròn
    center = (width // 2, height // 2)
    cv2.circle(img, center, 150, (255, 255, 255), 5)
    
    return img


def create_person_like_image(filename, width=800, height=600):
    """Tạo ảnh có hình người đơn giản"""
    img = np.ones((height, width, 3), dtype=np.uint8) * 200  # Background xám
    
    # Vẽ "người" đơn giản
    center_x = width // 2
    
    # Đầu (vòng tròn)
    cv2.circle(img, (center_x, 150), 60, (255, 200, 180), -1)
    
    # Thân (hình chữ nhật)
    cv2.rectangle(img, (center_x - 80, 220), (center_x + 80, 450), (100, 100, 200), -1)
    
    # Tay trái
    cv2.rectangle(img, (center_x - 150, 250), (center_x - 80, 350), (100, 100, 200), -1)
    
    # Tay phải
    cv2.rectangle(img, (center_x + 80, 250), (center_x + 150, 350), (100, 100, 200), -1)
    
    # Chân trái
    cv2.rectangle(img, (center_x - 60, 450), (center_x - 20, 580), (50, 50, 100), -1)
    
    # Chân phải
    cv2.rectangle(img, (center_x + 20, 450), (center_x + 60, 580), (50, 50, 100), -1)
    
    # Text
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, "Test Person", (center_x - 100, 50), font, 1, (0, 0, 0), 2)
    
    return img


def main():
    """Tạo các ảnh mẫu"""
    print("Tạo ảnh mẫu cho testing...")
    
    # Tạo thư mục data nếu chưa có
    os.makedirs("data", exist_ok=True)
    
    # Tạo 5 ảnh mẫu
    samples = [
        ("sample_1.jpg", create_sample_image),
        ("sample_2.jpg", create_sample_image),
        ("sample_3.jpg", create_sample_image),
        ("person_1.jpg", create_person_like_image),
        ("person_2.jpg", create_person_like_image),
    ]
    
    for filename, create_func in samples:
        filepath = os.path.join("data", filename)
        img = create_func(filename)
        cv2.imwrite(filepath, img)
        print(f"✓ Đã tạo: {filepath}")
    
    print()
    print("Hoàn thành! Đã tạo 5 ảnh mẫu trong thư mục data/")
    print()
    print("Lưu ý: Đây là ảnh mẫu đơn giản để test hệ thống.")
    print("Để test thật, hãy thay bằng ảnh selfie thật của bạn!")


if __name__ == "__main__":
    main()

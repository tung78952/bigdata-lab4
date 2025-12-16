# Custom Dockerfile với dependencies cài sẵn
FROM apache/spark:latest

USER root

# Cài đặt Python dependencies
RUN pip install --no-cache-dir \
    opencv-python-headless==4.8.1.78 \
    mediapipe==0.10.8 \
    numpy==1.24.3 \
    Pillow==10.1.0

# Tạo thư mục làm việc
RUN mkdir -p /opt/spark/work-dir /opt/spark/data /opt/spark/output /opt/spark/models

# Set working directory
WORKDIR /opt/spark/work-dir

# Switch back to spark user
USER spark

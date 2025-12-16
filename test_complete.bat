@echo off
REM All-in-one test script

echo ========================================
echo SPARK IMAGE BACKGROUND REMOVAL
echo Complete Test Script
echo ========================================
echo.

REM Step 1: Check system
echo [1/7] Kiem tra he thong...
python check_system.py
if errorlevel 1 (
    echo.
    echo Vui long khac phuc cac van de tren truoc khi tiep tuc!
    pause
    exit /b 1
)
echo.

REM Step 2: Create sample images
echo [2/7] Tao anh mau...
python create_sample_images.py
echo.

REM Step 3: Start cluster
echo [3/7] Khoi dong Spark cluster...
docker-compose up -d
echo.
echo Doi 20 giay de cluster khoi dong...
timeout /t 20 /nobreak
echo.

REM Step 4: Check cluster status
echo [4/7] Kiem tra cluster...
docker-compose ps
echo.

REM Step 5: Run processing
echo [5/7] Chay xu ly anh...
docker-compose exec -T spark-master /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/spark_image_processing.py
echo.

REM Step 6: Show results
echo [6/7] Ket qua:
echo.
echo Danh sach file output:
dir /b output\*_no_bg.*
echo.
if exist output\processing_log.txt (
    echo Noi dung log:
    type output\processing_log.txt
)
echo.

REM Step 7: Cleanup
echo [7/7] Don dep...
set /p cleanup="Ban co muon dung cluster khong? (Y/N): "
if /i "%cleanup%"=="Y" (
    docker-compose down
    echo Cluster da dung!
)
echo.

echo ========================================
echo HOAN THANH!
echo ========================================
echo.
echo Cac buoc tiep theo:
echo 1. Kiem tra file output trong thu muc output/
echo 2. Chay: git_push.bat de push len GitHub
echo 3. Submit link: https://github.com/tung78952/bigdata-lab4.git
echo.
pause

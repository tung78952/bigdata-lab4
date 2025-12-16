@echo off
echo ========================================
echo Spark Image Background Removal System
echo ========================================
echo.

:menu
echo Chon mot tuy chon:
echo 1. Di chuyen model file
echo 2. Khoi dong Spark Cluster
echo 3. Chay xu ly anh
echo 4. Xem ket qua
echo 5. Dung cluster
echo 6. Xem logs
echo 7. Mo Spark Web UI
echo 8. Thoat
echo.
set /p choice="Nhap lua chon (1-8): "

if "%choice%"=="1" goto move_model
if "%choice%"=="2" goto start_cluster
if "%choice%"=="3" goto run_processing
if "%choice%"=="4" goto view_results
if "%choice%"=="5" goto stop_cluster
if "%choice%"=="6" goto view_logs
if "%choice%"=="7" goto open_webui
if "%choice%"=="8" goto end

:move_model
echo.
echo Di chuyen model file...
if exist selfie_segmenter.tflite (
    move selfie_segmenter.tflite models\selfie_segmenter.tflite
    echo Model da duoc di chuyen thanh cong!
) else (
    echo Loi: Khong tim thay file selfie_segmenter.tflite
)
echo.
pause
goto menu

:start_cluster
echo.
echo Khoi dong Spark Cluster...
docker-compose up -d
echo.
echo Doi 15 giay de cluster khoi dong...
timeout /t 15 /nobreak
echo Cluster da san sang!
echo Truy cap Web UI: http://localhost:8080
echo.
pause
goto menu

:run_processing
echo.
echo Chay xu ly anh...
echo Dang kiem tra file anh trong thu muc data/...
dir /b data\*.jpg data\*.png data\*.jpeg 2>nul
if errorlevel 1 (
    echo Khong tim thay file anh trong thu muc data/
    echo Vui long copy anh vao thu muc data/ truoc
) else (
    echo.
    echo Bat dau xu ly...
    docker-compose exec -T spark-master /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/spark/work-dir/spark_image_processing.py
)
echo.
pause
goto menu

:view_results
echo.
echo Ket qua trong thu muc output/:
dir /b output\*_no_bg.*
echo.
if exist output\processing_log.txt (
    echo Noi dung log:
    type output\processing_log.txt
)
echo.
pause
goto menu

:stop_cluster
echo.
echo Dung Spark Cluster...
docker-compose down
echo Cluster da dung!
echo.
pause
goto menu

:view_logs
echo.
echo Logs cua Spark Cluster:
docker-compose logs --tail=50
echo.
pause
goto menu

:open_webui
echo.
echo Mo Spark Web UI...
start http://localhost:8080
echo.
pause
goto menu

:end
echo.
echo Tam biet!
exit

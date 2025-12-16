@echo off
REM Script tu dong commit va push len GitHub

echo ========================================
echo Git Commit and Push Script
echo ========================================
echo.

REM Kiem tra git da khoi tao chua
git status >nul 2>&1
if errorlevel 1 (
    echo Khoi tao Git repository...
    git init
    echo.
)

REM Cau hinh Git (chi chay neu chua cau hinh)
git config user.name >nul 2>&1
if errorlevel 1 (
    echo Cau hinh Git user...
    git config --global user.name "Tran Phan Thanh Tung"
    git config --global user.email "23521747@gm.uit.edu.vn"
    echo.
)

REM Hien thi trang thai
echo Trang thai hien tai:
git status
echo.

REM Add tat ca files
echo Them files vao staging...
git add .
echo.

REM Commit
set /p commit_msg="Nhap commit message (hoac Enter de dung message mac dinh): "
if "%commit_msg%"=="" (
    set commit_msg=feat: Xay dung he thong xu ly va xoa phong nen anh voi Spark
)
echo.
echo Commit voi message: %commit_msg%
git commit -m "%commit_msg%"
echo.

REM Kiem tra remote
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo Them remote repository...
    git remote add origin https://github.com/tung78952/bigdata-lab4.git
) else (
    echo Cap nhat remote repository...
    git remote set-url origin https://github.com/tung78952/bigdata-lab4.git
)
echo.

REM Push
echo Push len GitHub...
git branch -M main
git push -u origin main
echo.

if errorlevel 0 (
    echo ========================================
    echo THANH CONG!
    echo ========================================
    echo.
    echo Repository URL: https://github.com/tung78952/bigdata-lab4
    echo.
) else (
    echo ========================================
    echo LOI KHI PUSH
    echo ========================================
    echo.
    echo Neu gap loi authentication:
    echo 1. Tao Personal Access Token tren GitHub
    echo 2. Su dung token thay vi password
    echo.
    echo Hoac chay thu cong:
    echo git push -u origin main
    echo.
)

pause

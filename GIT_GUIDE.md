# Hướng Dẫn Git - Push lên GitHub

## Bước 1: Khởi tạo Git Repository (nếu chưa có)

```bash
cd d:\lab4
git init
```

## Bước 2: Cấu hình Git (lần đầu tiên)

```bash
git config --global user.name "Tran Phan Thanh Tung"
git config --global user.email "23521747@gm.uit.edu.vn"
```

## Bước 3: Di chuyển model file vào thư mục models

```bash
# Windows CMD
move selfie_segmenter.tflite models\

# PowerShell
Move-Item selfie_segmenter.tflite models\
```

## Bước 4: Add tất cả files

```bash
git add .
```

## Bước 5: Commit

```bash
git commit -m "feat: Xay dung he thong xu ly va xoa phong nen anh voi Spark"
```

## Bước 6: Thêm remote repository

```bash
git remote add origin https://github.com/tung78952/bigdata-lab4.git
```

Nếu đã có remote, update lại:

```bash
git remote set-url origin https://github.com/tung78952/bigdata-lab4.git
```

## Bước 7: Push lên GitHub

```bash
# Nếu lần đầu
git branch -M main
git push -u origin main

# Lần sau
git push
```

---

## Các Lệnh Git Hữu Ích

### Kiểm tra trạng thái

```bash
git status
```

### Xem lịch sử commit

```bash
git log --oneline
```

### Xem remote

```bash
git remote -v
```

### Tạo branch mới

```bash
git checkout -b feature/new-feature
```

### Merge branch

```bash
git checkout main
git merge feature/new-feature
```

### Pull code mới nhất

```bash
git pull origin main
```

---

## Quy Tắc Commit Message

- `feat:` - Thêm tính năng mới
- `fix:` - Sửa lỗi
- `docs:` - Cập nhật documentation
- `style:` - Format code, không thay đổi logic
- `refactor:` - Refactor code
- `test:` - Thêm tests
- `chore:` - Maintenance tasks

### Ví dụ:

```bash
git commit -m "feat: Them Spark streaming support"
git commit -m "fix: Sua loi out of memory khi xu ly large batch"
git commit -m "docs: Cap nhat README voi performance benchmarks"
```

---

## Troubleshooting

### Lỗi: "fatal: remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/tung78952/bigdata-lab4.git
```

### Lỗi: "Permission denied (publickey)"

→ Sử dụng HTTPS thay vì SSH hoặc setup SSH key

### Lỗi: "Updates were rejected"

```bash
git pull origin main --rebase
git push origin main
```

### Xóa file khỏi Git nhưng giữ local

```bash
git rm --cached filename
```

---

## GitHub Repository URL

🔗 https://github.com/tung78952/bigdata-lab4.git

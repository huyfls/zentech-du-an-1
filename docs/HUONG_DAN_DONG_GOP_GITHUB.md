# Hướng dẫn đóng góp code lên GitHub cho thành viên Nhóm 1

Mỗi bạn tự tạo commit **bằng tài khoản GitHub của mình**, ngay trên trình duyệt. Không cần cài Git, khoảng 10 phút.
Repo: https://github.com/huyfls/zentech-du-an-1

## Nhóm làm việc với branch thế nào

```
main      ← bản ổn định để nộp và demo. Không ai sửa thẳng vào đây.
develop   ← bản đang phát triển. Mọi Pull Request của thành viên gửi vào đây.
 ├─ feature/kiem-thu-windows   ← branch riêng của từng bạn, mỗi việc một branch
 ├─ docs/phan-tich-khao-sat
 └─ fix/sua-chinh-ta-bao-cao
```

Quy trình 1 việc: **tạo branch → sửa và commit → mở Pull Request vào `develop` → trưởng nhóm duyệt và Merge**.
Khi `develop` ổn định, trưởng nhóm mở Pull Request từ `develop` vào `main`.

Đặt tên branch: `feature/...` (thêm mới), `fix/...` (sửa lỗi), `docs/...` (tài liệu). Viết thường, không dấu, nối bằng dấu gạch ngang.

---

## Phần A – Dành cho thành viên

### Bước 1. Fork repo về tài khoản của mình

Đăng nhập GitHub, mở repo, bấm **Fork** (góc trên bên phải) → **bỏ tick "Copy the main branch only"** (để có cả `develop`) → **Create fork**.
GitHub tạo một bản sao tại `github.com/<tên-của-bạn>/zentech-du-an-1`. Bạn sửa thoải mái trên bản này.

![Nút Fork ở góc trên bên phải trang repo](img/github/1_fork.png)

### Bước 2. Chuyển sang branch `develop` trong bản fork

Trong bản fork, bấm nút chọn branch (đang ghi `main`) ở góc trên bên trái danh sách file → chọn **develop**.

> Bản fork không có `develop`? Bỏ tick "Copy the main branch only" khi Fork, hoặc làm trên `main` của fork, đến bước 5 chọn base là `develop` là được.

### Bước 3. Sửa file và commit vào một branch mới

1. Mở file cần sửa, ví dụ `docs/HUONG_DAN_CHAY_TREN_WINDOWS.md`.
2. Bấm biểu tượng **bút chì ✏️** (Edit this file) ở góc phải khung nội dung.

![Biểu tượng bút chì để sửa file ngay trên trình duyệt](img/github/2_file.png)

3. Sửa nội dung. Muốn thêm file mới: vào thư mục → **Add file** → **Create new file** (hoặc **Upload files** cho ảnh, tài liệu).
4. Bấm **Commit changes...** → điền:
    - **Commit message:** ghi rõ làm gì, ví dụ `Ghi kết quả chạy thử trên Windows 11`
    - Chọn **Create a new branch for this commit and start a pull request**
    - Tên branch: ví dụ `feature/kiem-thu-windows`
5. Bấm **Propose changes**.

### Bước 4. Mở Pull Request vào `develop` của repo chính

GitHub chuyển sang trang **Open a pull request**. Kiểm tra dòng chọn branch ở trên cùng:

- **base repository:** `huyfls/zentech-du-an-1`, **base:** `develop`  ← quan trọng, không chọn `main`
- **head repository:** bản fork của bạn, **compare:** branch vừa tạo

![Dòng chọn base và compare khi tạo Pull Request](img/github/3_compare.png)

Ghi tiêu đề và mô tả ngắn (làm gì, vì sao) → **Create pull request**. Gửi link PR vào nhóm Zalo.

### Bước 5. Trưởng nhóm duyệt

Trưởng nhóm có thể bình luận yêu cầu sửa thêm. Muốn sửa tiếp, quay lại **chính branch đó trong bản fork**, sửa và commit; PR tự cập nhật.
Khi được Merge, commit của bạn vào `develop` với **tên tài khoản của bạn**.

### Lần sau làm việc mới

Vào bản fork → bấm **Sync fork** → **Update branch** để lấy code mới nhất, rồi làm lại từ Bước 2.

---

## Phần B – Gợi ý việc cho từng bạn

**Việc của từng người đã được phân trong `docs/PHAN_CONG_NHOM.md`** (hạn gửi PR: Thứ 6, 04/12/2026). Bảng dưới là danh sách việc gốc để chọn thêm hoặc đổi.
Chọn việc mình **thật sự làm**, để thầy hỏi về commit thì trả lời được.

| Việc | File | Gợi ý tên branch |
|---|---|---|
| Chạy thử `windows\1_cai_dat.bat` và `2_chay_web.bat` trên Windows, ghi kết quả, lỗi gặp và cách xử lý | `docs/HUONG_DAN_CHAY_TREN_WINDOWS.md` | `docs/kiem-thu-windows` |
| Viết phần phân tích khảo sát mình đã làm | `docs/ZenTech_Phan_Tich_Khao_Sat.md` | `docs/phan-tich-khao-sat` |
| Thêm link Figma và ảnh thiết kế | `docs/ZenTech_UIUX_Specification.md` | `docs/thiet-ke-figma` |
| Tự đi hết kịch bản demo, ghi chỗ thấy khó hiểu, đề xuất sửa | `docs/HUONG_DAN_THUYET_TRINH.md` | `docs/kich-ban-demo` |
| Sửa câu chữ, lỗi chính tả trong báo cáo | `docs/BAO_CAO_TONG_KET_TRUOC_KIEM_TRA.md` | `fix/chinh-ta-bao-cao` |
| Viết thêm 1 bài kiểm tra tự động | `scratch/flow_tests.py` | `feature/test-...` |

---

## Phần C – Dành cho trưởng nhóm

### Duyệt và Merge một Pull Request

1. Vào tab **Pull requests** của repo → mở PR.
2. Tab **Files changed**: xem thay đổi. Cần sửa thì bấm vào dòng để bình luận.
3. Ổn thì bấm **Merge pull request** → chọn **Create a merge commit** (giữ nguyên tên tác giả từng commit) → **Confirm merge**.
4. Bấm **Delete branch** nếu PR từ branch trong repo chính.

### Đưa `develop` lên `main`

Vào **Pull requests** → **New pull request** → base: `main`, compare: `develop` → **Create pull request** → **Merge**.

### Khóa `main` (làm 1 lần, bắt buộc phải qua Pull Request)

Việc này đổi cài đặt bảo mật của repo nên trưởng nhóm tự bấm:

1. Repo → **Settings** → **Branches** (menu trái, mục Code and automation).
2. **Add classic branch protection rule** → Branch name pattern: `main`.
3. Tick **Require a pull request before merging**; ở ô *Required approvals* để **0** (để trưởng nhóm tự merge được PR của mình).
4. Tick **Do not allow bypassing the above settings** (áp dụng cả cho admin).
5. Không tick *Allow force pushes* và *Allow deletions*.
6. **Create**. Từ đây không ai đẩy thẳng vào `main` được nữa.

### Ghi nhận phần việc làm ngoài GitHub

Phần một bạn đã làm thật nhưng trưởng nhóm commit hộ (ví dụ file khảo sát), ghi thêm dòng sau vào cuối lời commit:

```
Co-authored-by: Tên Thành Viên <email-gắn-với-tài-khoản-GitHub-của-bạn-ấy>
```

Chỉ dùng cho phần bạn ấy **thực sự đã làm**. Email lấy ở GitHub của bạn ấy: **Settings → Emails** (dạng `số+tên@users.noreply.github.com` nếu bật ẩn email).

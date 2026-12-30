# cgpl-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
"Code-Guided Policy Learning" (arXiv:2612.46251, Yaoyutong Shen và
cộng sự, nộp 29/12/2026). Chỉ đọc abstract chính thức nên không huấn
luyện policy hay chạy robot nào; lab này kiểm tra các con số tự hàm ý
điều gì và abstract bỏ trống điều gì.

## Abstract nói gì

CGPL dùng coding agent dựng "giáo viên chương trình" vòng kín từ trạng
thái đặc quyền của simulator, chưng cất on-policy sang policy nhận ảnh
RGB; thêm Student-Aware Teacher Refinement: agent chẩn đoán lỗi của
học trò rồi sửa chương trình giáo viên để dễ học hơn. Kết quả: thành
công trung bình 98,4% trên DexJoCo và 94,4% trên EmbodiedSWE với
policy CNN--MLP chỉ 3,1--4,5M tham số, hơn baseline learning-based
mạnh nhất 23,2 và 28,1 điểm phần trăm. Zero-shot sim-to-real trên ba
task thật, có tổng quát hóa vị trí vật, phục hồi lỗi và bền với nhiễu
ngoài. Abstract không in số task/episode, điểm từng task, tên/cỡ
baseline, chi phí dựng giáo viên (số vòng lặp agent, token, giờ mô
phỏng), ablation của refinement, hay tỉ lệ thành công trên robot thật.

## Phát hiện

- **Baseline hàm ý 75,2% và 66,3%** (98,4−23,2; 94,4−28,1). Tính theo
  thất bại: DexJoCo hỏng 1,6% so với 24,8% của baseline — cắt
  29/31 ≈ 93,55% số thất bại; EmbodiedSWE hỏng 5,6% so với 33,7% —
  cắt 281/337 ≈ 83,38%. Tỉ lệ thành công chỉ gấp 123/94 ≈ 1,31x và
  944/663 ≈ 1,42x: điểm phần trăm nghe vừa, tỉ lệ thất bại mới là
  phần ấn tượng — nhưng baseline là ai, cỡ bao nhiêu, dữ liệu huấn
  luyện thế nào thì abstract không nói, nên chưa biết so sánh có
  cùng ngân sách dữ liệu/đặc quyền simulator hay không.
- **Trung bình che được task yếu**: nếu trung bình không trọng số
  theo task, 98,4% trên 20 task vẫn tương thích một task chỉ 68%
  (mọi task còn lại 100%); 94,4% trên 10 task tương thích một task
  44%, trên 20 task tương thích một task 0%. Số task/episode và điểm
  từng task không in nên không biết độ đều thật.
- **Policy nhỏ, nhưng chi phí chuyển chỗ**: 3,1--4,5M tham số (lớn
  nhất gấp 45/31 ≈ 1,45x nhỏ nhất) là phía suy luận. Abstract mở đầu
  bằng chi phí/độ trễ của agent điều khiển trực tiếp nhưng không in
  con số nào cho cả hai phía: không độ trễ policy, không chi phí
  dựng + sửa giáo viên bằng coding agent. Tiết kiệm được bao nhiêu
  sau khi khấu hao khâu dựng giáo viên thì chưa tính được.
- **Giáo viên thấy trạng thái đặc quyền, học trò chỉ thấy RGB**:
  khoảng cách thông tin này là trung tâm phương pháp, nhưng tỉ lệ
  thành công của chính giáo viên chương trình không in — không biết
  học trò đạt bao nhiêu phần của trần giáo viên, và refinement đóng
  góp bao nhiêu (không ablation số trong abstract).
- **Sim-to-real ba task, không số**: "zero-shot" trên 3 task thật
  không kèm tỉ lệ thành công/số lượt thử, nên khẳng định tổng quát
  hóa/phục hồi lỗi/bền nhiễu là định tính ở cấp abstract. Tỉ lệ hỏng
  EmbodiedSWE gấp 7/2 = 3,5x DexJoCo trong mô phỏng; ngoài thật chưa
  có mẫu số.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest -v
```

Thư viện chuẩn thuần, số học Fraction chính xác.

## English summary

Exact-Fraction audit of the Code-Guided Policy Learning abstract
(arXiv:2612.46251): 98.4% DexJoCo / 94.4% EmbodiedSWE average success
with 3.1-4.5M-parameter CNN-MLP policies, +23.2/+28.1 points over the
strongest learning-based baselines, zero-shot sim-to-real on three
tasks. Findings: implied baselines are 75.2%/66.3%, so CGPL removes
93.55%/83.38% of baseline failures while success ratios are only
1.31x/1.42x; an unweighted 94.4% average over 20 tasks is compatible
with a 0% worst task, and no task/episode counts are printed; the
small policy is the inference side only, with no teacher-construction
cost or latency figures to amortize against; the programmatic
teacher's own success rate and the refinement ablation are absent;
the three real-robot tasks carry no success rates or trial counts.

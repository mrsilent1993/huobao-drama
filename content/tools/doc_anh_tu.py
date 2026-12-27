"""Đọc lời Anh Tư bằng giọng mẫu 0 (đọc nối tiếp từ mẫu, không đổi giọng bản đọc khác).

Cài: uv venv --python 3.11 env
     uv pip install --python env/bin/python torch==2.7.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cpu
     uv pip install --python env/bin/python voxcpm soundfile
Dùng: env/bin/python doc_anh_tu.py loi.txt      (chạy nền, khoảng 1 phút mỗi câu)
loi.txt, mỗi dòng: ra.wav|số hạt giống|câu cần đọc
Đọc xong phải nghe lại từng câu; câu nào sai dấu thì đổi số hạt giống. Chữ đầu câu hay lạc dấu
(ví dụ "Cai đội"): cho đọc kèm vài chữ dẫn phía trước rồi cắt bỏ.
Mẫu dùng ở đây là mẫu 0 đã khử ồn. Đừng dùng thẳng mẫu gốc: mẫu gốc có gió nền, máy nhái luôn
tiếng gió và giọng ra bị rè. Bản đọc từ mẫu sạch không cần lọc thêm.
"""
import pathlib, subprocess, sys, tempfile

import soundfile as sf
import torch
from voxcpm import VoxCPM

MAU = pathlib.Path(__file__).resolve().parents[1] / "lam-son/giong/mau/Anh-Tu-mau-sach.mp3"
LOI_MAU = "Mười năm, em chỉ mong họ đi. Hôm nay họ đi thật, em lại đứng vẫy tay."

if __name__ == "__main__":
    ref = tempfile.mkdtemp() + "/mau.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MAU), "-ar", "48000", "-ac", "1", ref], check=True)
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cpu")
    for dong in open(sys.argv[1], encoding="utf-8"):
        if not dong.strip():
            continue
        ra, hat, loi = dong.rstrip("\n").split("|")
        torch.manual_seed(int(hat))
        y = m.generate(text=loi, prompt_wav_path=ref, prompt_text=LOI_MAU, reference_wav_path=ref,
                       cfg_value=2.0, inference_timesteps=10)
        sf.write(ra, y, m.tts_model.sample_rate)
        print(ra, round(len(y) / m.tts_model.sample_rate, 1), "giây", flush=True)

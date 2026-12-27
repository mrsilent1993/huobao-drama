"""Đọc lời Anh Tư bằng giọng mẫu 0 (đọc nối tiếp từ mẫu, không đổi giọng bản đọc khác).

Cài: uv venv --python 3.11 env
     uv pip install --python env/bin/python torch==2.7.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cpu
     uv pip install --python env/bin/python voxcpm soundfile
Dùng: env/bin/python doc_anh_tu.py loi.txt      (chạy nền, khoảng 1 phút mỗi câu)
loi.txt, mỗi dòng: ra.wav|số hạt giống|câu cần đọc
Đọc xong phải nghe lại từng câu; câu nào sai dấu thì đổi số hạt giống. Lọc ồn bằng:
ffmpeg -i ra.wav -af "highpass=f=70,afftdn=nr=18:nf=-36:tn=1" -ar 44100 -ac 1 sach.wav
"""
import pathlib, subprocess, sys, tempfile

import soundfile as sf
import torch
from voxcpm import VoxCPM

MAU = pathlib.Path(__file__).resolve().parents[1] / "lam-son/giong/mau/Anh-Tu-da-duyet.mp3"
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

"""Đổi giọng một câu có sẵn sang giọng mẫu (Chatterbox VC), giữ nguyên nhịp nói để khớp miệng.

Cài một lần vào môi trường riêng (Python 3.12, chạy CPU được, khoảng 20 giây cho 10 giây tiếng):
    uv venv -p 3.12 env
    uv pip install -p env/bin/python torch==2.6.0+cpu torchaudio==2.6.0+cpu --index-url https://download.pytorch.org/whl/cpu
    uv pip install -p env/bin/python chatterbox-tts==0.1.7 "setuptools<80" soundfile --extra-index-url https://download.pytorch.org/whl/cpu

Chạy:
    env/bin/python doi_giong.py mau.mp3 vao.wav:ra.wav:1 vao.wav:ra2.wav:2 ...   (số cuối: hạt giống, đổi số ra bản khác)

Giọng Anh Tư đã duyệt: lam-son/giong/mau/Anh-Tu-da-duyet.mp3

Kinh nghiệm (tập 18 cảnh 6, 7):
- Tách giọng khỏi tiếng nền trước (demucs), đổi xong trộn lại với nền gốc.
- Cắt tiếng chó, tiếng động ra khỏi giọng, không thì máy biến thành chữ "à".
- Câu dài: tách từng câu ngắn. Chữ bị méo thì làm chậm trước (atempo=0.8) rồi tăng lại sau (atempo=1.25).
- Tiếng ra là 24000 Hz: đổi về tần số của bản trộn trước khi ghép, không thì giọng bị nhanh và cao vọt.
- Chạy 3-4 hạt giống mỗi câu, chép lời lại để chọn bản đúng từng chữ.
- Chỉ dùng với giọng AI của kênh hoặc giọng của người đã đồng ý.
"""
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    import soundfile as sf
    import torch
    from chatterbox.vc import ChatterboxVC

    may = ChatterboxVC.from_pretrained("cpu")
    may.set_target_voice(sys.argv[1])
    for viec in sys.argv[2:]:
        vao, ra, hat = viec.rsplit(":", 2)
        torch.manual_seed(int(hat))
        tieng = may.generate(vao)[0].numpy()
        sf.write(ra, tieng, may.sr)
        print(ra, f"{len(tieng) / may.sr:.1f} giây", flush=True)


if __name__ == "__main__":
    main()

"""Tập 1, bản dọc 9:16. Cùng lời đọc, sử liệu và giọng đọc với bản 16:9 (ep.py); chỉ đổi khung, bố cục và máy.

Khung dọc: chuyển động theo chiều cao và chiều sâu (cẩu, tiến vào, đi theo sau, tilt) mạnh hơn trượt ngang;
công trình đặt ở 1/3 trên, chữ kết ở khoảng trời phía trên, phụ đề cao hơn đáy để tránh thanh nút của app.
"""
import copy
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("ep16", os.path.join(os.path.dirname(__file__), "ep.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

EP = copy.deepcopy(_m.EP)
EP.update({
    "slug": "ep01-great-pyramid-9x16",
    "vo_from": "ep01-great-pyramid",
    "aspect": "9:16",
    "title_en": "POV: You're building the Great Pyramid (9:16)",
})

VERTICAL = {
    "V": " Vertical framing: the half-built pyramid in the upper third against the pink sky, the village roofs and "
         "paths filling the lower two thirds.",
    "B": " Vertical framing: the bright doorway at the top of the frame, the glowing ovens and steam in the middle, "
         "a basket of loaves in the near foreground at the bottom.",
    "S": " Vertical framing: the painted block face fills the lower half, the crew and ropes soft in the upper half.",
    "R": " Vertical framing: the oars and water in the lower third, the boat and quay in the middle, the pyramid "
         "small near the top.",
    "H": " Vertical framing seen from behind and below the team: ropes rising up the frame toward the sledge and the "
         "pyramid wall filling the top.",
    "T": " Vertical framing: the pyramid in the lower half, a tall empty sky above it for the end title.",
}
for k, extra in VERTICAL.items():
    EP["scenes"][k] = EP["scenes"][k] + extra

CAM = [
    ("Aerial push in from high above the desert toward the village and the half-built pyramid, pyramid in the upper "
     "third; dawn light; atmospheric haze over the valley; leading lines of the paths rising up the frame.",
     "Toàn cảnh xa dọc: kim tự tháp ở 1/3 trên, làng và lối đi phía dưới",
     "Aerial Push In · cao · Golden Hour · Atmospheric Haze · Leading Lines (dọc)"),
    ("Medium shot, slow push in past the steaming bread ovens toward the bright doorway, eye level; volumetric "
     "shafts of light from the doorway through the steam; three planes: loaves near, ovens middle, doorway far.",
     "Trung cảnh dọc: lò bánh, hơi nước, cửa sáng phía trên",
     "Push In (thay Trucking: khung dọc hợp chiều sâu) · ngang mắt · Volumetric Light · Steam · Layered Depth"),
    ("Extreme close-up of the red ochre marks with a macro lens, then rack focus up to the crew lifting their ropes; "
     "backlit by the low morning sun.",
     "Đặc tả dọc: vết sơn ở nửa dưới, đội thợ mờ ở nửa trên",
     "Extreme Close-Up · Rack Focus (từ dưới lên) · Backlight · Macro"),
    ("Crane up from the oars at water level, foreground anchor the wet oar blade, rising to reveal the quay and the "
     "pyramid at the top of the frame; golden morning light; haze over the river.",
     "Từ mái chèo lên bến, kim tự tháp nhỏ ở đỉnh khung",
     "Crane Up (mạnh nhất ở khung dọc) · Golden Hour · Atmospheric Haze · Foreground Interest"),
    ("Follow shot behind the hauling team up the ramp, low angle; hard sun; dust kicked up by the sledge; leading "
     "lines of the ropes rising toward the pyramid wall.",
     "Toàn cảnh dọc từ sau lưng đội kéo, dây kéo dẫn mắt lên tường kim tự tháp",
     "Follow Shot (thay Tracking ngang) · Low Angle · Hard Light · Dust · Leading Lines"),
    ("Locked-off extreme long shot from the desert, time-lapse as the sunset light sweeps across the pyramid into "
     "blue hour; pyramid in the lower half, negative space of sky above for the end title.",
     "Toàn cảnh xa dọc: kim tự tháp nửa dưới, chữ \"Which era next?\" ở khoảng trời phía trên",
     "Static Locked-Off · Timelapse Landscape · Golden Hour → Blue Hour · Negative Space (trên)"),
]
for c, (cam, shot_vi, cam_vi) in zip(EP["clips"], CAM):
    c["camera"], c["shot_vi"], c["camera_vi"] = cam, shot_vi, cam_vi

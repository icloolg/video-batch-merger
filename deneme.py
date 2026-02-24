import os
from moviepy import VideoFileClip, concatenate_videoclips

input_folder = "input"
output_folder = "data_output"

os.makedirs(output_folder, exist_ok=True)

# Uzantısı.avi
videos = sorted([f for f in os.listdir(input_folder) if f.lower().endswith(".avi")])

print(f"Toplam {len(videos)} adet .avi dosyası bulundu.")

group_size = 5

for i in range(0, len(videos), group_size):
    group = videos[i:i + group_size]

    if len(group) < group_size:
        print(f"Son grup {len(group)} video içeriyor, 5'e tamamlanmadığı için atlandı.")
        break

    clips = []
    try:
        for video in group:
            video_path = os.path.join(input_folder, video)
            clip = VideoFileClip(video_path)
            clips.append(clip)

        if clips:
            final_clip = concatenate_videoclips(clips, method="compose")
            output_filename = f"group_{i // group_size + 1:03d}.mp4"
            output_path = os.path.join(output_folder, output_filename)

            print(f"Birleştiriliyor: {output_filename}...")

            # AVI'den MP4'e dönüştürme
            final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac", logger=None)

            # Temizlik
            final_clip.close()
            for clip in clips:
                clip.close()

            print(f"Tamamlandı: {output_path}")

    except Exception as e:
        print(f"Grup işlenirken hata: {e}")

print("--- İşlem sona erdi ---")
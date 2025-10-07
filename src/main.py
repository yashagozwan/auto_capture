import cv2
import os
import time

# === Konfigurasi ===
person_name = "yasha"  # nama folder dataset
dataset_dir = "dataset"  # folder utama penyimpanan
capture_interval = 2  # jeda antar capture (detik)
max_photos = 10  # jumlah foto yang diambil
img_size = (200, 200)  # ukuran square (width, height)

# === Siapkan folder dataset ===
save_path = os.path.join(dataset_dir, person_name)
os.makedirs(save_path, exist_ok=True)

# === Inisialisasi webcam ===
cam = cv2.VideoCapture(0)
if not cam.isOpened():
    print("Tidak dapat membuka kamera!")
    exit()

count = 0
last_capture_time = time.time()

print("Tekan 'q' untuk keluar lebih awal.")
while True:
    ret, frame = cam.read()
    if not ret:
        print("Gagal membaca frame dari kamera.")
        break

    # === (Opsional) Flip horizontal agar seperti cermin ===
    frame = cv2.flip(frame, 1)

    # Tampilkan video di window
    cv2.imshow("Webcam Capture (200x200)", frame)

    # Ambil gambar otomatis tiap interval
    if time.time() - last_capture_time >= capture_interval:
        # === Resize ke 200x200 ===
        resized = cv2.resize(frame, img_size)

        # Simpan hasil capture
        filename = os.path.join(save_path, f"{person_name}_{count+1}.jpg")
        cv2.imwrite(filename, resized)
        print(f"[+] Gambar disimpan: {filename}")
        count += 1
        last_capture_time = time.time()

        if count >= max_photos:
            print("Selesai mengambil gambar.")
            break

    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()

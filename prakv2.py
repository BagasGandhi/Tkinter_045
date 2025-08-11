import tkinter as tk
from tkinter import ttk

def hasil_prediksi():
    """Fungsi yang akan dipanggil saat tombol 'Hasil Prediksi' diklik."""
    label_hasil.config(text="prodi Teknologi Informasi")

# Membuat window utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("450x550")
root.config(bg="#EBF0F1" )

# Mengatur font
font_judul = ("Helvetica", 14, "bold")
font_label = ("Geneva", 10)

# Frame untuk judul dan tombol
frame_atas = tk.Frame(root, padx=10, pady=10)
frame_atas.pack(pady=5)

# Label judul
label_judul = tk.Label(frame_atas, text="Aplikasi prediksi Prodi Pilihan", font=font_judul)
label_judul.pack()

# Frame untuk input nilai
frame_input = tk.Frame(root, padx=10, pady=10)
frame_input.pack()

# Membuat 10 input nilai
label_inputs = []
entry_inputs = []
for i in range(10):
    label = tk.Label(frame_input, text=f"Nilai Mata Pelajaran {i+1}:", font=font_label)
    label.grid(row=i, column=0, sticky="w", pady=2)
    entry = tk.Entry(frame_input, width=20)
    entry.grid(row=i, column=1, pady=5, padx=5)
    label_inputs.append(label)
    entry_inputs.append(entry)

# Membuat Label untuk pilihan
jurusan_label = ttk.Label(root, text="Pilih Jurusan Anda:", font=("Arial", 12))
jurusan_label.pack(pady=5)
jurusan_combo = ttk.Combobox(root, values=["Teknologi Informasi"], state="readonly", font=("Arial", 11))
jurusan_combo.current(0)
jurusan_combo.pack(pady=5)

result_label = ttk.Label(root, text="", font=("Arial", 12, "bold"), foreground="blue")
result_label.pack(pady=20)

def hasil_prediksi():
    result_label.config(text="Prodi Pilihan: Teknologi Informasi")

predict_button = ttk.Button(root, text="Hasil Prediksi", command=hasil_prediksi)
predict_button.pack(pady=10)

root.mainloop()

# Frame untuk tombol dan hasil
frame_bawah = tk.Frame(root, padx=10, pady=10)
frame_bawah.pack(pady=10)

# Tombol "Hasil Prediksi"
tombol_hasil = tk.Button(frame_bawah, text="Hasil Prediksi", command=hasil_prediksi)
tombol_hasil.pack(pady=5)

# Label luaran hasil prediksi
label_hasil = tk.Label(frame_bawah, text="", font=font_label)
label_hasil.pack()

# Menjalankan main loop
root.mainloop()
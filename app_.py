import matplotlib.pyplot as plt
import networkx as nx

# DATA ASLI DARI JURNAL (Penomoran Rule Positif Diurutkan Baru & Basis Total Sampel)
DATA_JURNAL = {
    "total_sampel": 160,
    "positif_rule1": 3,  # GDP > 120 & BMI Normal
    "positif_rule2": 1,  # GDP > 120 & BMI Over & TD Normal
    "positif_rule3": 6,  # GDP > 120 & BMI Over & TD Hipertensi
    "total_positif": 10  # Total Positif: 3 + 1 + 6 = 10 orang
}

# Menghitung BMI
def hitung_bmi(berat, tinggi_cm):
    """Menghitung BMI dan menentukan kategori sesuai standar medis."""
    tinggi_m = tinggi_cm / 100
    bmi_score = berat / (tinggi_m ** 2)
    if bmi_score < 18.5: #Apabila skor BMI kurang dari 18.5, maka terkategori underweight
        return bmi_score, "Underweight (< 18.5)"
    elif 18.5 <= bmi_score <= 24.9: #Apabila skor BMI besar sama dengan 18.5 dan kurang sama dari 24.9, maka terkategori normal
        return bmi_score, "Normal (18.5 - 24.9)"
    else:
        return bmi_score, "Overweight (>= 25.0)" #Apabila tidak keduanya, maka terkategori overweight

# Menentukan kategori tensi (tekanan darah)
def tentukan_kategori_td(sistolik):
    """Menentukan kategori tekanan darah sistolik."""
    if sistolik < 90:#Apabila tensi kurang dari 90, maka terkategori rendah
        return "TD Rendah (< 90)"
    elif 90 <= sistolik <= 120: #Apabila tensi besar sama dengann 90 dan kurang sama dengan 120, maka terkategori normal
        return "TD Normal (90 - 120)"
    else:
        return "TD Hipertensi (> 120)" #Apabila tidak keduanya, maka akan terkategori hipertensi

# Kode pembuatan visualisasi
def tampilkan_visualisasi(path_dilewati, ringkasan_stat):
    """Membuat grafik Pohon Keputusan secara dinamis dengan range medis dan penomoran baru."""
    G = nx.DiGraph()

    # Struktur Edges (Semua jalur masuk, NEGATIF tanpa keterangan nomor rule)
    edges = [
        ("GDP", "> 120 mg/dL"), ("GDP", "< 120 mg/dL"),
        ("< 120 mg/dL", "NEGATIF "), ("> 120 mg/dL", "Analisis BMI"),
        ("Analisis BMI", "Underweight (< 18.5)"),
        ("Analisis BMI", "Normal (18.5 - 24.9)"),
        ("Analisis BMI", "Overweight (>= 25.0)"),
        ("Underweight (< 18.5)", "NEGATIF  "),
        ("Normal (18.5 - 24.9)", "POSITIF (Rule 1)"),
        ("Overweight (>= 25.0)", "Cek Tensi"),
        ("Cek Tensi", "TD Rendah (< 90)"),
        ("Cek Tensi", "TD Normal (90 - 120)"),
        ("Cek Tensi", "TD Hipertensi (> 120)"),
        ("TD Rendah (< 90)", "NEGATIF   "),
        ("TD Normal (90 - 120)", "POSITIF (Rule 2)"),
        ("TD Hipertensi (> 120)", "POSITIF (Rule 3)")
    ]
    G.add_edges_from(edges)

    # Koordinat posisi node agar seimbang antara cabang positif dan negatif
    pos = {
        "GDP": (0, 10), "< 120 mg/dL": (2.5, 9), "> 120 mg/dL": (-2.5, 9),
        "NEGATIF ": (2.5, 7.5), "Analisis BMI": (-2.5, 8),
        "Underweight (< 18.5)": (-5, 7), "Normal (18.5 - 24.9)": (-2.5, 7), "Overweight (>= 25.0)": (0, 7),
        "NEGATIF  ": (-5, 5.5), "POSITIF (Rule 1)": (-2.5, 5.5),
        "Cek Tensi": (0, 6),
        "TD Rendah (< 90)": (-1.5, 5), "TD Normal (90 - 120)": (0, 5), "TD Hipertensi (> 120)": (1.5, 5),
        "NEGATIF   ": (-1.5, 3.8), "POSITIF (Rule 2)": (0, 3.8), "POSITIF (Rule 3)": (1.5, 3.8)
    }

    plt.figure(figsize=(16, 11))
    colors = []
    for node in G.nodes():
        # Mengecek jalur aktif user
        if any(p in node for p in path_dilewati): colors.append('#FF3131') # Merah untuk jalur user
        elif "POSITIF" in node: colors.append('#FFB2B2') # Pink untuk alternatif positif
        elif "NEGATIF" in node: colors.append('#B2FFB2') # Hijau untuk hasil negatif
        else: colors.append('#D1EAFF') # Biru untuk proses analisis

    # Menggambar grafik pohon keputusan
    nx.draw(G, pos, with_labels=True, node_size=6500, node_color=colors,
            font_size=7.5, font_weight="bold", arrows=True, edge_color='gray', width=1.5)

    # Kotak Informasi Statistik di samping grafik
    plt.text(-6.8, 9.5, "STATISTIK VALIDASI JURNAL", fontsize=10, fontweight='bold', bbox=dict(facecolor='white', edgecolor='black'))
    plt.text(-6.8, 6.5, ringkasan_stat, fontsize=9, verticalalignment='top', bbox=dict(facecolor='#f9f9f9', alpha=0.9))

    plt.title("Visualisasi Pohon Keputusan Diagnosa Diabetes (Berdasarkan Data Jurnal)", fontsize=14, fontweight='bold')
    plt.show()

def main():
    print("="*85)
    print("      SISTEM PAKAR DIAGNOSA DIABETES - VALIDASI DATA JURNAL (160 SAMPEL)      ")
    print("="*85)

    try:
        # Input Data User
        g = float(input("1. Masukkan Gula Darah Puasa (mg/dL): "))
        bb = float(input("2. Masukkan Berat Badan (kg): "))
        tb = float(input("3. Masukkan Tinggi Badan (cm): "))
        td = float(input("4. Masukkan Tekanan Darah Sistolik (mmHg): "))

        bmi_val, bmi_kat = hitung_bmi(bb, tb)
        td_kat = tentukan_kategori_td(td)
        path_user = ["GDP"]

        total_sampel = DATA_JURNAL['total_sampel'] # Menggunakan 160 sebagai basis pembagi utama
        total_p = DATA_JURNAL['total_positif']

        print(f"\n[HASIL ANALISIS TUBUH]: BMI {bmi_val:.1f} ({bmi_kat}), Tensi {td_kat}")

        # LOGIKA PERCABANGAN BERDASARKAN RULES JURNAL
        if g < 120:
            path_user.extend(["< 120 mg/dL", "NEGATIF "])
            hasil = "RISIKO RENDAH"
            validasi = "GDP < 120 mg/dL. Berdasarkan data jurnal, 100% sampel pada jalur ini adalah Negatif."
        else:
            path_user.extend(["> 120 mg/dL", "Analisis BMI"])
            if "Underweight" in bmi_kat:
                path_user.extend(["Underweight", "NEGATIF  "])
                hasil = "RISIKO RENDAH"
                validasi = "GDP > 120 mg/dL dan BMI Underweight. Berdasarkan data jurnal, 100% sampel pada jalur ini adalah Negatif."
            elif "Normal" in bmi_kat:
                path_user.extend(["Normal", "POSITIF (Rule 1)"])
                kasus = DATA_JURNAL['positif_rule1']
                persen_pos = (kasus / total_sampel) * 100
                persen_neg = 100 - persen_pos
                hasil = "POTENSI POSITIF (Rule 1)"
                validasi = f"Kemungkinan Positif: {persen_pos:.2f}% (Rule 1), Kemungkinan Negatif: {persen_neg:.2f}% (Berdasarkan proporsi {kasus} dari {total_sampel} sampel jurnal)."
            elif "Overweight" in bmi_kat:
                path_user.extend(["Overweight", "Cek Tensi"])
                if "Rendah" in td_kat:
                    path_user.extend(["TD Rendah", "NEGATIF   "])
                    hasil = "RISIKO RENDAH"
                    validasi = "GDP > 120 mg/dL, BMI Overweight, dan Tensi Rendah. Berdasarkan data jurnal, 100% sampel pada jalur ini adalah Negatif."
                elif "Normal" in td_kat:
                    path_user.extend(["TD Normal", "POSITIF (Rule 2)"])
                    kasus = DATA_JURNAL['positif_rule2']
                    persen_pos = (kasus / total_sampel) * 100
                    persen_neg = 100 - persen_pos
                    hasil = "POTENSI POSITIF (Rule 2)"
                    validasi = f"Kemungkinan Positif: {persen_pos:.2f}% (Rule 2), Kemungkinan Negatif: {persen_neg:.2f}% (Berdasarkan proporsi {kasus} dari {total_sampel} sampel jurnal)."
                elif "Hipertensi" in td_kat:
                    path_user.extend(["TD Hipertensi", "POSITIF (Rule 3)"])
                    kasus = DATA_JURNAL['positif_rule3']
                    persen_pos = (kasus / total_sampel) * 100
                    persen_neg = 100 - persen_pos
                    hasil = "POTENSI POSITIF (Rule 3)"
                    validasi = f"Kemungkinan Positif: {persen_pos:.2f}% (Rule 3), Kemungkinan Negatif: {persen_neg:.2f}% (Berdasarkan proporsi {kasus} dari {total_sampel} sampel jurnal)."

        # Ringkasan Persentase Kasus Terhadap 160 Populasi Sampel Jurnal
        p1 = (DATA_JURNAL['positif_rule1'] / total_sampel) * 100
        p2 = (DATA_JURNAL['positif_rule2'] / total_sampel) * 100
        p3 = (DATA_JURNAL['positif_rule3'] / total_sampel) * 100
        p_total_positif = (total_p / total_sampel) * 100

        stat_text = (
            f"Total Sampel Jurnal: {total_sampel} Kasus\n"
            f"Total Kasus Positif: {total_p} Kasus ({p_total_positif:.2f}%)\n\n"
            f"PROPORSAL KASUS POSITIF\n"
            f"DARI TOTAL POPULASI:\n"
            f"- Rule 1 (BMI Normal): {p1:.2f}% sampel (berdasarkan Rule 1)\n"
            f"- Rule 2 (TD Normal) : {p2:.2f}% sampel (berdasarkan Rule 2)\n"
            f"- Rule 3 (Hipertensi): {p3:.2f}% sampel (berdasarkan Rule 3)\n\n"
            f"Akurasi Prediksi: 100%\n"
            f"(Berdasarkan data latih jurnal)"
        )

        print("-" * 60)
        print(f"DIAGNOSA AKHIR : {hasil}")
        print(f"KETERANGAN     : {validasi}")
        print("-" * 60)

        tampilkan_visualisasi(path_user, stat_text)

    except ValueError:
        print("\nError: Masukkan angka yang valid untuk data medis!")

if __name__ == "__main__":
    main()
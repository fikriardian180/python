from collections import deque

class AntrianWahana:
    def __init__(self, nama_wahana, kapasitas_per_sesi):
        self.nama_wahana = nama_wahana
        self.kapasitas = kapasitas_per_sesi
        self.antrian = deque()
        self.nomor_tiket = 1

    def tambah_pengunjung(self, nama):
        tiket = f"W-{self.nomor_tiket:03d}"
        data_pengunjung = {"tiket": tiket, "nama": nama}
        self.antrian.append(data_pengunjung) # Operasi Enqueue
        self.nomor_tiket += 1
        print(f"✅ [{tiket}] {nama} berhasil masuk ke dalam antrian.")

    def mulai_wahana(self):
        if not self.antrian:
            print("⚠️ Antrian kosong! Tidak ada pengunjung yang menunggu.")
            return

        print(f"\n🎢 Memulai sesi wahana {self.nama_wahana} (Kapasitas maks: {self.kapasitas} orang)...")
        peserta_sesi = []
        
        # Mengeluarkan pengunjung sesuai kapasitas wahana (Operasi Dequeue)
        for _ in range(min(self.kapasitas, len(self.antrian))):
            pengunjung = self.antrian.popleft()
            peserta_sesi.append(f"{pengunjung['nama']} ({pengunjung['tiket']})")

        print("Pengunjung yang naik pada sesi ini:")
        for p in peserta_sesi:
            print(f"  - {p}")
        print(f"Sisa antrian saat ini: {len(self.antrian)} orang.\n")

    def lihat_antrian(self):
        print(f"\n--- Daftar Antrian Wahana {self.nama_wahana} ---")
        if not self.antrian:
            print("Antrian saat ini kosong.")
        else:
            for urutan, pengunjung in enumerate(self.antrian, start=1):
                posisi = " (Berikutnya)" if urutan == 1 else ""
                print(f"{urutan}. [{pengunjung['tiket']}] {pengunjung['nama']}{posisi}")
        print(f"Total menunggu: {len(self.antrian)} orang")
        print("-" * 40)

def main():
    # Inisialisasi wahana dengan kapasitas 3 orang per putaran
    wahana = AntrianWahana("Roller Coaster Halilintar", kapasitas_per_sesi=3)

    while True:
        print(f"\n=== SISTEM ANTRIAN: {wahana.nama_wahana.upper()} ===")
        print("1. Tambah Pengunjung (Enqueue)")
        print("2. Panggil Pengunjung Masuk Wahana (Dequeue)")
        print("3. Lihat Daftar Antrian (Peek/Display)")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            nama = input("Masukkan nama pengunjung: ").strip()
            if nama:
                wahana.tambah_pengunjung(nama)
            else:
                print("❌ Nama tidak boleh kosong.")
        elif pilihan == "2":
            wahana.mulai_wahana()
        elif pilihan == "3":
            wahana.lihat_antrian()
        elif pilihan == "4":
            print("Sistem antrian ditutup. Terima kasih!")
            break
        else:
            print("❌ Pilihan tidak valid, silakan masukkan angka 1-4.")

if __name__ == "__main__":
    main()
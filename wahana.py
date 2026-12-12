from collections import deque

class Wahana:
    def __init__(self, nama_wahana, kapasitas_per_sesi):
        self.nama_wahana = nama_wahana
        self.kapasitas = kapasitas_per_sesi
        self.antrian = deque()
        self.nomor_tiket = 1
        
    def tambah_pengunjung(self, nama):
        tiket = f"W-{self.nomor_tiket:03d}"
        self.antrian.append((tiket, nama))
        self.nomor_tiket += 1
        print(f"[{tiket}] {nama} berhasil masuk ke dalam antrian.")
        
    def mulai_wahana(self):
        if not self.antrian:
            print("Antrian kosong! Tidak ada pengunjung yang menunggu.")
            return
        
        print(f"\nMemulai sesi wahana {self.nama_wahana} (Kapasitas maks: {self.kapasitas} orang)...")
        peserta_sesi = []
        
        for _ in range(min(self.kapasitas, len(self.antrian))):
            tiket, nama = self.antrian.popleft()
            peserta_sesi.append(f"{nama} ({tiket})")
        
        print("Pengunjung yang naik pada sesi ini:")
        for p in peserta_sesi:
            print(f"  - {p}")
        print(f"Sisa antrian saat ini: {len(self.antrian)} orang.\n")
    
    def lihat_antrian(self):
        print(f"\n--- Daftar Antrian Wahana {self.nama_wahana} ---")
        if not self.antrian:
            print("Antrian saat ini kosong.")
        else:
            for urutan, (tiket, nama) in enumerate(self.antrian, start=1):
                posisi = " (Berikutnya)" if urutan == 1 else ""
                print(f"{urutan}. [{tiket}] {nama}{posisi}")
        print(f"Total menunggu: {len(self.antrian)} orang")
        print("-" * 40)

# Sejajar di luar class Wahana
def main():
    wahana = Wahana("Roller Coaster Halilintar", kapasitas_per_sesi=3)
    
    while True:
        print(f"\n=== SISTEM ANTRIAN: {wahana.nama_wahana.upper()} ===")
        print("1. Tambah Pengunjung (Enqueue)")
        print("2. Panggil Pengunjung Masuk Wahana (Dequeue)")
        print("3. Lihat Daftar Antrian (Peek/Display)")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ").strip()
        
        if pilihan == "1":
            nama = input("Masukkan nama pengunjung: ").strip()
            if nama: # Validasi agar nama kosong tidak masuk antrian
                wahana.tambah_pengunjung(nama)
            else:
                print("Nama tidak boleh kosong!")
        elif pilihan == "2":
            wahana.mulai_wahana()
        elif pilihan == "3":
            wahana.lihat_antrian()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan sistem antrian ini!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            
if __name__ == "__main__":
    main()
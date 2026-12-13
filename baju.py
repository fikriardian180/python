"""
Aplikasi Simulasi Tumpukan Baju (Implementasi Struktur Data Stack)
Prinsip: LIFO (Last In, First Out) - Baju yang terakhir ditaruh akan diambil pertama kali.
"""

class TumpukanBaju:
    def __init__(self):
        # Inisialisasi list kosong sebagai wadah tumpukan (stack)
        self.tumpukan = []

    def is_empty(self):
        """Mengecek apakah tumpukan baju kosong."""
        return len(self.tumpukan) == 0

    def push(self, nama_baju):
        """
        Menambahkan baju ke bagian paling atas tumpukan (Operasi Push).
        
        Parameter:
            nama_baju (str): Nama atau jenis baju yang akan ditumpuk.
        """
        self.tumpukan.append(nama_baju)
        print(f"[+] Baju '{nama_baju}' berhasil diletakkan di tumpukan paling atas.")

    def pop(self):
        """
        Mengambil dan menghapus baju dari bagian paling atas tumpukan (Operasi Pop).
        
        Return:
            str: Nama baju yang diambil, atau None jika tumpukan kosong.
        """
        if self.is_empty():
            print("[!] Tumpukan kosong! Tidak ada baju yang bisa diambil.")
            return None
        baju_diambil = self.tumpukan.pop()
        print(f"[-] Baju '{baju_diambil}' telah diambil dari tumpukan paling atas.")
        return baju_diambil

    def peek(self):
        """
        Melihat baju yang berada di posisi paling atas tanpa mengambilnya (Operasi Peek/Top).
        
        Return:
            str: Nama baju paling atas, atau None jika tumpukan kosong.
        """
        if self.is_empty():
            print("[!] Tumpukan kosong.")
            return None
        print(f"[i] Baju paling atas saat ini adalah: '{self.tumpukan[-1]}'")
        return self.tumpukan[-1]

    def tampilkan_tumpukan(self):
        """Menampilkan seluruh isi tumpukan baju dari atas ke bawah."""
        print("\n--- Kondisi Tumpukan Baju Saat Ini ---")
        if self.is_empty():
            print("(Tumpukan Kosong)")
        else:
            # Menampilkan dari indeks terakhir (paling atas) ke indeks 0 (paling bawah)
            for i in range(len(self.tumpukan) - 1, -1, -1):
                posisi = " <-- (Paling Atas)" if i == len(self.tumpukan) - 1 else ""
                print(f"| {self.tumpukan[i]} |{posisi}")
        print("--------------------------------------\n")


# ==========================================
# Program Utama (Menu Interaktif)
# ==========================================
def main():
    lemari = TumpukanBaju()

    while True:
        print("=== MENU TUMPUKAN BAJU ===")
        print("1. Taruh baju ke tumpukan (Push)")
        print("2. Ambil baju paling atas (Pop)")
        print("3. Lihat baju paling atas (Peek)")
        print("4. Lihat semua tumpukan baju")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            baju = input("Masukkan nama/warna baju: ")
            lemari.push(baju)
        elif pilihan == '2':
            lemari.pop()
        elif pilihan == '3':
            lemari.peek()
        elif pilihan == '4':
            lemari.tampilkan_tumpukan()
        elif pilihan == '5':
            print("Program selesai. Terima kasih!")
            break
        else:
            print("[!] Pilihan tidak valid, silakan masukkan angka 1-5.\n")

if __name__ == "__main__":
    main()


UKURAN_TABLE = 10
hash_table = [None] * UKURAN_TABLE

def fungsi_hash(kode_produk):
    return kode_produk % 10

def tambah_produk(kode, nama, harga):
    indeks = fungsi_hash(kode)
    indeks_awal = indeks
    
    while hash_table[indeks] is not None:
        if hash_table[indeks]['kode'] == kode:
            hash_table[indeks] = {'kode': kode, 'nama': nama, 'harga': harga}
            print(f"Data Katalog dengan kode {kode} berhasil diperbarui.")
            return True
        
        indeks = (indeks + 1) % UKURAN_TABLE
        if indeks == indeks_awal:
            print("Katalog sudah penuh! Tidak bisa menambah produk baru.")
            return False
            
    hash_table[indeks] = {'kode': kode, 'nama': nama, 'harga': harga}
    print(f"Produk '{nama}' berhasil ditambahkan ke Katalog Toko.")
    return True


def cari_produk(kode_cari):
    indeks = fungsi_hash(kode_cari)
    indeks_awal = indeks
    
    while hash_table[indeks] is not None:
        if hash_table[indeks]['kode'] == kode_cari:
            return hash_table[indeks], indeks
        
        indeks = (indeks + 1) % UKURAN_TABLE
        if indeks == indeks_awal:
            break
            
    return None, -1

def insertion_sort_harga(daftar_produk):
    for i in range(1, len(daftar_produk)):
        key_item = daftar_produk[i]
        j = i - 1
        while j >= 0 and daftar_produk[j]['harga'] > key_item['harga']:
            daftar_produk[j + 1] = daftar_produk[j]
            j -= 1
        daftar_produk[j + 1] = key_item
    return daftar_produk

def tampilkan_hash_table():
    print("\n" + "="*53)
    print(f"{'ISI HASH TABLE UTAMA (FUNGSI HASH: KODE % 10)':^53}")
    print("="*53)
    print(f"{'Indeks':<8} | {'Kode':<6} | {'Nama Produk':<15} | {'Harga':<14}")
    print("-"*53)
    for i in range(UKURAN_TABLE):
        if hash_table[i] is not None:
            p = hash_table[i]
            print(f"[{i}]      | {p['kode']:<6} | {p['nama']:<15} | Rp{p['harga']:>11,}")
        else:
            print(f"[{i}]      | {'-':<6} | {'(Kosong)':<15} | {'-':>14}")
    print("="*53)

def tampilkan_hasil_pengurutan():
    produk_terisi = [p for p in hash_table if p is not None]
    
    if not produk_terisi:
        print("\nKatalog kosong. Tidak ada data untuk diurutkan.")
        return

    produk_terurut = insertion_sort_harga(produk_terisi)
    
    print("\n" + "="*43)
    print(f"{'DAFTAR PRODUK TERURUT (HARGA)':^43}")
    print("="*43)
    print(f"{'Kode':<6} | {'Nama Produk':<15} | {'Harga':<14}")
    print("-"*43)
    for p in produk_terurut:
        print(f"{p['kode']:<6} | {p['nama']:<15} | Rp{p['harga']:>11,}")
    print("="*43)

def menu_utama():

    data_uji = [
        (101, "Mouse", 120000),
        (205, "Keyboard", 250000),
        (118, "Flashdisk", 85000),
        (310, "Monitor", 1750000),
        (412, "Printer", 950000)
    ]
    for kode, nama, harga in data_uji:
        tambah_produk(kode, nama, harga)
        
    while True:
        print("\n" + "="*40)
        print(f"{'SISTEM MANAJEMEN TOKO ELEKTRONIK GABRIEL VERRY':^40}")
        print("="*40)
        print("1. Tambah Data Produk Baru")
        print("2. Tampilkan Data Produk Toko")
        print("3. Cari Data Produk (Berdasarkan Kode)")
        print("4. Urutkan Produk Penjualan Toko (Berdasarkan Harga)")
        print("5. Keluar dari Sistem")
        print("="*40)
        
        pilihan = input("Pilih menu (1-5): ").strip()
        
        if pilihan == '1':
            print("\n TAMBAH DATA PRODUK")
            try:
                kode = int(input("Masukkan Kode Produk (Angka): "))
                nama = input("Masukkan Nama Produk        : ")
                harga = int(input("Masukkan Harga (Angka)      : "))
                tambah_produk(kode, nama, harga)
            except ValueError:
                print("Input Kode dan Harga harus berupa angka bulat!")
                
        elif pilihan == '2':
            tampilkan_hash_table()
            
        elif pilihan == '3':
            print("\n--- PENCARIAN DATA PRODUK ---")
            try:
                kode_cari = int(input("Masukkan Kode Produk yang dicari: "))
                hasil, idx = cari_produk(kode_cari)
                if hasil:
                    print(f"\n Produk ditemukan di Indeks Hash [{idx}]")
                    print(f" -> Nama  : {hasil['nama']}")
                    print(f" -> Harga : Rp{hasil['harga']:,}")
                else:
                    print(f"\n Produk dengan kode {kode_cari} tidak ditemukan.")
            except ValueError:
                print(" Input kode harus berupa angka!")
                
        elif pilihan == '4':
            tampilkan_hasil_pengurutan()
            
        elif pilihan == '5':
            print("\nTerima kasih! ")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 1-5.")


if __name__ == "__main__":
    menu_utama()
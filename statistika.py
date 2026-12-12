import math


def hitung_statistika(data):
    n = len(data)
    data_urut = sorted(data)

    jumlah = sum(data)
    mean = jumlah / n

    if n % 2 == 1:
        median = data_urut[n // 2]
    else:
        kiri = data_urut[n // 2 - 1]
        kanan = data_urut[n // 2]
        median = (kiri + kanan) / 2

    frekuensi = {}
    for angka in data:
        if angka in frekuensi:
            frekuensi[angka] += 1
        else:
            frekuensi[angka] = 1

    frekuensi_tertinggi = max(frekuensi.values())
    if frekuensi_tertinggi == 1:
        modus = "Tidak ada, semua nilai muncul satu kali"
    else:
        modus = []
        for angka, jumlah_muncul in frekuensi.items():
            if jumlah_muncul == frekuensi_tertinggi:
                modus.append(angka)

    nilai_minimum = data_urut[0]
    nilai_maksimum = data_urut[-1]
    jangkauan = nilai_maksimum - nilai_minimum

    jumlah_simpangan_mutlak = 0
    jumlah_simpangan = 0
    for angka in data:
        simpangan = angka - mean
        jumlah_simpangan_mutlak += abs(simpangan)
        jumlah_simpangan += simpangan ** 2

    simpangan_rata_rata = jumlah_simpangan_mutlak / n
    varians_populasi = jumlah_simpangan / n
    simpangan_baku_populasi = math.sqrt(varians_populasi)

    print("=" * 48)
    print("HASIL PERHITUNGAN STATISTIKA DESKRIPTIF")
    print("=" * 48)
    print(f"Data awal       : {data}")
    print(f"Data diurutkan  : {data_urut}")
    print(f"Banyak data (n) : {n}")

    print("\nUKURAN PEMUSATAN")
    print("1. Mean = jumlah seluruh data / banyak data")
    print(f"   = {jumlah} / {n}")
    print(f"   = {mean:.2f}")
    print("2. Median")
    print(f"   = {median}")
    print("3. Modus")
    print(f"   = {modus}")

    print("\nUKURAN PENYEBARAN")
    print("1. Jangkauan = nilai terbesar - nilai terkecil")
    print(f"   = {nilai_maksimum} - {nilai_minimum} = {jangkauan}")
    print(f"2. Simpangan rata-rata = {simpangan_rata_rata:.2f}")
    print("3. Varians populasi")
    print(f"   = {varians_populasi:.2f}")
    print("4. Simpangan baku populasi")
    print(f"   = {simpangan_baku_populasi:.2f}")

    if n > 1:
        varians_sampel = jumlah_simpangan / (n - 1)
        simpangan_baku_sampel = math.sqrt(varians_sampel)
        print(f"   Varians sampel = {varians_sampel:.2f}")
        print(f"   Simpangan baku sampel = {simpangan_baku_sampel:.2f}")

        if mean != 0:
            kv_populasi = simpangan_baku_populasi / mean * 100
            kv_sampel = simpangan_baku_sampel / mean * 100
            print(f"5. Koefisien variasi populasi = {kv_populasi:.2f}%")
            print(f"   Koefisien variasi sampel = {kv_sampel:.2f}%")
        else:
            print("5. Koefisien variasi tidak bisa dihitung karena mean = 0")
    else:
        print("   Varians sampel tidak bisa dihitung karena data hanya satu.")

    print("=" * 48)


while True:
    input_user = input(
        "Masukkan data angka, pisahkan dengan spasi "
        "(contoh: 7 4 5 6 8 6): "
    )

    try:
        data = []
        for teks in input_user.split():
            angka = float(teks)
            if not math.isfinite(angka):
                raise ValueError
            if angka.is_integer():
                angka = int(angka)
            data.append(angka)

        if not data:
            raise ValueError

        hitung_statistika(data)
        break
    except ValueError:
        print("Input tidak valid. Masukkan angka dan pisahkan dengan spasi.\n")

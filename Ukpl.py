def generate_grading(ujian, tugas):
    total = (ujian + tugas) / 2  # nilai akhir = rata-rata
    if ujian < 0 or ujian > 100 or tugas < 0 or tugas > 100 or total < 0 or total > 100:
        return "FM"  # Kesalahan input
    elif total >= 85:
        return "A"
    elif total >= 75:
        return "B"
    elif total >= 60:
        return "C"
    else:
        return "D"

def run_bva_manual():
    print("\n=== Boundary Value Analysis (BVA) ===")
    while True:
        try:
            ujian = int(input("Masukkan nilai Ujian (atau ketik 0 untuk keluar): "))
            if ujian == 0:
                break
            tugas = int(input("Masukkan nilai Tugas: "))
            hasil = generate_grading(ujian, tugas)
            print(f"Ujian: {ujian}, Tugas: {tugas}, Rata-rata: {(ujian+tugas)/2}, Hasil: {hasil}\n")
        except ValueError:
            print("Input harus berupa angka!\n")

# -------------------------------
# State Transition Testing (STT)
# -------------------------------

class LoginSystem:
    def __init__(self):
        self.state = "Waiting"
        self.attempts = 0

    def input_password(self, password):
        if self.state == "Locked":
            return "Akun terkunci. Tidak bisa login."

        if password == "12345":  # Password benar
            self.state = "LoggedIn"
            self.attempts = 0
            return "Login berhasil!"
        else:
            self.attempts += 1
            if self.attempts >= 3:
                self.state = "Locked"
                return "Login gagal 3 kali. Akun terkunci."
            else:
                self.state = "Waiting"
                return f"Password salah. Percobaan ke-{self.attempts}."

def run_stt_manual():
    print("\n=== State Transition Testing (STT) ===")
    system = LoginSystem()
    while True:
        inp = input("Masukkan password (atau ketik 'exit' untuk keluar): ")
        if inp.lower() == "exit":
            break
        awal = system.state
        hasil = system.input_password(inp)
        akhir = system.state
        print(f"Input: {inp} | Status Awal: {awal} | Output: {hasil} | Status Akhir: {akhir}\n")

# -------------------------------
# Main Program
# -------------------------------

if __name__ == "__main__":
    print("=" * 50)
    print("Program Pengujian Black Box Testing")
    print("=" * 50)
    
    system = LoginSystem()
    
    # Loop untuk autentikasi
    while system.state != "LoggedIn" and system.state != "Locked":
        password = input("\nMasukkan password: ")
        hasil = system.input_password(password)
        print(hasil)
    
    # Jika login berhasil, jalankan BVA
    if system.state == "LoggedIn":
        print("\n" + "=" * 50)
        run_bva_manual()
    else:
        print("\n⛔ Program tertutup karena akun terkunci.")

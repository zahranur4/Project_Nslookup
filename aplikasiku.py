import customtkinter as ctk
import socket
import subprocess
import threading

# --- KONFIGURASI TEMA WARNA (White & Maroon) ---
MAROON_DARK = "#800000"   # Maroon Gelap (Untuk Tombol/Header)
MAROON_LIGHT = "#A52A2A"  # Maroon Terang (Untuk Efek Hover Tombol)
WHITE = "#FFFFFF"         # Putih Bersih (Background Utama)
OFF_WHITE = "#F9F9F9"     # Putih Tulang (Background Kotak Input)
TEXT_COLOR = "#800000"    # Warna Teks Utama

# Set Mode ke "Light" (Terang) agar latar belakangnya putih
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue") 

class NetworkApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Konfigurasi Jendela Utama
        self.title("Network Tools - Zahra")
        self.geometry("600x600")
        self.configure(fg_color=WHITE) # Paksa latar belakang jadi Putih
        
        # Grid Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- HEADER (Identitas) ---
        # Frame Header pakai warna Maroon biar elegan
        self.frame_header = ctk.CTkFrame(self, corner_radius=0, fg_color=MAROON_DARK)
        self.frame_header.grid(row=0, column=0, sticky="ew")
        
        self.lbl_title = ctk.CTkLabel(self.frame_header, text="NETWORK TOOLKIT PRO", font=ctk.CTkFont(size=22, weight="bold"), text_color=WHITE)
        self.lbl_title.pack(pady=(15, 5))
        
        # Warna teks identitas dibuat agak krem/emas muda biar kontras di atas maroon
        self.lbl_nama = ctk.CTkLabel(self.frame_header, text="Nama: Zahra Nur'azizah Lutfiani | NPM: 714240052", text_color="#FFDAB9", font=ctk.CTkFont(size=12)) 
        self.lbl_nama.pack(pady=(0, 15))

        # --- TABVIEW (Menu Utama) ---
        # Kustomisasi Tab agar senada dengan Maroon
        self.tabview = ctk.CTkTabview(self, width=500, fg_color=WHITE, 
                                      segmented_button_fg_color=OFF_WHITE, 
                                      segmented_button_selected_color=MAROON_DARK, 
                                      segmented_button_selected_hover_color=MAROON_LIGHT,
                                      segmented_button_unselected_hover_color="#EEE",
                                      text_color=MAROON_DARK)
        self.tabview.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        
        self.tab_ns = self.tabview.add("🔍 Nslookup")
        self.tab_ping = self.tabview.add("⚡ Ping Test")

        # ================= TAB 1: NSLOOKUP =================
        self.lbl_ns = ctk.CTkLabel(self.tab_ns, text="Masukkan Domain Website:", font=("Arial", 14, "bold"), text_color=TEXT_COLOR)
        self.lbl_ns.pack(pady=10)

        self.entry_ns = ctk.CTkEntry(self.tab_ns, placeholder_text="Contoh: ulbi.ac.id", width=350, height=40, 
                                     border_color=MAROON_DARK, fg_color=OFF_WHITE, text_color="black")
        self.entry_ns.pack(pady=5)

        self.btn_ns = ctk.CTkButton(self.tab_ns, text="Cek IP Address", command=self.run_nslookup, 
                                    fg_color=MAROON_DARK, hover_color=MAROON_LIGHT, height=40, font=("Arial", 12, "bold"))
        self.btn_ns.pack(pady=15)

        # Kotak Hasil
        self.res_ns = ctk.CTkTextbox(self.tab_ns, width=450, height=150, corner_radius=10, 
                                     border_color=MAROON_DARK, border_width=2, fg_color=OFF_WHITE, text_color="black")
        self.res_ns.pack(pady=10)
        self.res_ns.insert("0.0", "Hasil pencarian akan muncul di sini...\n")
        self.res_ns.configure(state="disabled")

        # ================= TAB 2: PING =================
        self.lbl_ping = ctk.CTkLabel(self.tab_ping, text="Masukkan IP / Host:", font=("Arial", 14, "bold"), text_color=TEXT_COLOR)
        self.lbl_ping.pack(pady=10)

        self.entry_ping = ctk.CTkEntry(self.tab_ping, placeholder_text="Contoh: 8.8.8.8", width=350, height=40, 
                                       border_color=MAROON_DARK, fg_color=OFF_WHITE, text_color="black")
        self.entry_ping.pack(pady=5)

        self.btn_ping = ctk.CTkButton(self.tab_ping, text="Mulai Ping", command=self.start_ping_thread, 
                                      fg_color=MAROON_DARK, hover_color=MAROON_LIGHT, height=40, font=("Arial", 12, "bold"))
        self.btn_ping.pack(pady=15)

        self.res_ping = ctk.CTkTextbox(self.tab_ping, width=450, height=150, corner_radius=10, 
                                       border_color=MAROON_DARK, border_width=2, fg_color=OFF_WHITE, text_color="black")
        self.res_ping.pack(pady=10)
        self.res_ping.insert("0.0", "Log Ping akan muncul di sini...\n")
        self.res_ping.configure(state="disabled")

        # --- TOMBOL RESET ---
        self.btn_reset = ctk.CTkButton(self, text="Reset Semua", fg_color="transparent", 
                                       border_width=2, border_color=MAROON_DARK, text_color=MAROON_DARK, 
                                       hover_color="#FFE4E1", command=self.reset_form)
        self.btn_reset.grid(row=2, column=0, padx=20, pady=20)

    # --- LOGIKA PROGRAM ---
    def update_textbox(self, textbox, text):
        textbox.configure(state="normal")
        textbox.delete("0.0", "end")
        textbox.insert("0.0", text)
        textbox.configure(state="disabled")

    def run_nslookup(self):
        domain = self.entry_ns.get()
        if not domain:
            self.update_textbox(self.res_ns, "⚠️ Masukkan domain terlebih dahulu!")
            return
        
        self.update_textbox(self.res_ns, "⏳ Sedang mencari...")
        self.update() # Paksa update UI

        try:
            ip = socket.gethostbyname(domain)
            hasil = f"✅ BERHASIL!\n\nDomain : {domain}\nAlamat IP : {ip}"
            self.update_textbox(self.res_ns, hasil)
        except socket.gaierror:
            self.update_textbox(self.res_ns, f"❌ ERROR:\nTidak dapat menemukan IP untuk '{domain}'.")

    def start_ping_thread(self):
        host = self.entry_ping.get()
        if not host:
            self.update_textbox(self.res_ping, "⚠️ Masukkan Host/IP dulu!")
            return
        
        self.btn_ping.configure(state="disabled", text="Sedang Ping...")
        self.update_textbox(self.res_ping, "⏳ Sedang melakukan ping... Mohon tunggu...")
        
        # Jalankan di background thread
        threading.Thread(target=self.run_ping, args=(host,), daemon=True).start()

    def run_ping(self, host):
        try:
            # Creationflags untuk menyembunyikan popup cmd di Windows
            command = ["ping", "-n", "3", host]
            output = subprocess.check_output(command, shell=True, text=True, creationflags=0x08000000)
            self.update_textbox(self.res_ping, output)
        except subprocess.CalledProcessError:
            self.update_textbox(self.res_ping, "❌ Ping Gagal (Request Timed Out) atau Host tidak ditemukan.")
        except Exception as e:
            self.update_textbox(self.res_ping, f"Error: {str(e)}")
        finally:
            self.btn_ping.configure(state="normal", text="Mulai Ping")

    def reset_form(self):
        self.entry_ns.delete(0, "end")
        self.entry_ping.delete(0, "end")
        self.update_textbox(self.res_ns, "Hasil pencarian akan muncul di sini...\n")
        self.update_textbox(self.res_ping, "Log Ping akan muncul di sini...\n")

if __name__ == "__main__":
    app = NetworkApp()
    app.mainloop()
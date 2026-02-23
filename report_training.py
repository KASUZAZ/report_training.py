import time
import sys

def banner():
    print("="*50)
    print("      WHATSAPP REPORTING TRAINING TOOL")
    print("           Created by: kasuzaz")
    print("="*50)
    print("[!] Purpose: Cyber Security Training Only")
    print("[!] Assignment: DKM Computer System Administration")
    print("="*50)

def simulate_reporting(target_number, report_count):
    print(f"\n[+] Memulakan simulasi laporan untuk: {target_number}")
    print("[+] Menyambung ke Server Simulasi...")
    time.sleep(2)
    
    for i in range(1, report_count + 1):
        # Simulasi proses penghantaran paket laporan
        sys.stdout.write(f"\r[Sent] Laporan #{i} telah dihantar ke sistem moderator...")
        sys.stdout.flush()
        time.sleep(0.3) # Delay supaya nampak realistik semasa demo
        
    print("\n\n" + "="*50)
    print("Satus: SIMULASI SELESAI")
    print(f"Jumlah Laporan: {report_count}")
    print("Nota: Dalam realiti, pihak WhatsApp akan menyemak log perbualan.")
    print("="*50)

def main():
    banner()
    try:
        target = input("Masukkan No. Telefon Sasaran (Contoh: 60123456789): ")
        count = int(input("Masukkan Bilangan Laporan untuk Simulasi (Max 100): "))
        
        if count > 100:
            print("[!] Had simulasi adalah 100 untuk mengelakkan beban sistem.")
            count = 100
            
        confirm = input(f"\nAdakah anda pasti ingin melapor {target}? (y/n): ")
        if confirm.lower() == 'y':
            simulate_reporting(target, count)
        else:
            print("[-] Operasi dibatalkan.")
            
    except ValueError:
        print("[!] Ralat: Sila masukkan nombor yang sah.")
    except KeyboardInterrupt:
        print("\n[!] Program dihentikan oleh pengguna.")

if __name__ == "__main__":
    main()

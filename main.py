"""
System Information Tool
=========================
Display detailed system information: OS, CPU, RAM, disk, network, GPU.
Beautiful terminal dashboard. Zero external dependencies.
"""

import platform
import os
import sys
import socket
import subprocess
import json
from datetime import datetime


def get_os_info():
    """Get operating system information."""
    return {
        "System": platform.system(),
        "OS": platform.platform(),
        "Version": platform.version(),
        "Architecture": platform.machine(),
        "Hostname": socket.gethostname(),
        "Username": os.getlogin() if hasattr(os, 'getlogin') else "Unknown",
    }


def get_cpu_info():
    """Get CPU information."""
    info = {
        "Processor": platform.processor() or "Unknown",
        "Cores (Physical)": os.cpu_count() // 2 if os.cpu_count() else "Unknown",
        "Cores (Logical)": os.cpu_count() or "Unknown",
    }
    
    # Windows: get CPU name from wmic
    if sys.platform == "win32":
        try:
            result = subprocess.run(
                ["wmic", "cpu", "get", "name"],
                capture_output=True, text=True
            )
            lines = [l.strip() for l in result.stdout.strip().split("\n") if l.strip() and l.strip() != "Name"]
            if lines:
                info["Processor"] = lines[0]
        except:
            pass
        
        # CPU speed
        try:
            result = subprocess.run(
                ["wmic", "cpu", "get", "MaxClockSpeed"],
                capture_output=True, text=True
            )
            lines = [l.strip() for l in result.stdout.strip().split("\n") if l.strip() and l.strip() != "MaxClockSpeed"]
            if lines:
                info["Max Speed"] = f"{int(lines[0]) / 1000:.2f} GHz"
        except:
            pass
    
    return info


def get_ram_info():
    """Get RAM information."""
    info = {}
    
    if sys.platform == "win32":
        try:
            result = subprocess.run(
                ["wmic", "ComputerSystem", "get", "TotalPhysicalMemory"],
                capture_output=True, text=True
            )
            lines = [l.strip() for l in result.stdout.strip().split("\n") if l.strip() and l.strip() != "TotalPhysicalMemory"]
            if lines:
                total_bytes = int(lines[0])
                info["Total RAM"] = f"{total_bytes / (1024**3):.1f} GB"
        except:
            pass
        
        try:
            result = subprocess.run(
                ["wmic", "OS", "get", "FreePhysicalMemory"],
                capture_output=True, text=True
            )
            lines = [l.strip() for l in result.stdout.strip().split("\n") if l.strip() and l.strip() != "FreePhysicalMemory"]
            if lines:
                free_kb = int(lines[0])
                info["Free RAM"] = f"{free_kb / (1024**2):.1f} GB"
        except:
            pass
    
    elif sys.platform == "linux":
        try:
            with open("/proc/meminfo", "r") as f:
                for line in f:
                    if "MemTotal" in line:
                        kb = int(line.split()[1])
                        info["Total RAM"] = f"{kb / (1024**2):.1f} GB"
                    elif "MemAvailable" in line:
                        kb = int(line.split()[1])
                        info["Free RAM"] = f"{kb / (1024**2):.1f} GB"
        except:
            pass
    
    return info


def get_disk_info():
    """Get disk information."""
    disks = []
    
    if sys.platform == "win32":
        try:
            result = subprocess.run(
                ["wmic", "logicaldisk", "get", "DeviceID,Size,FreeSpace,FileSystem"],
                capture_output=True, text=True
            )
            for line in result.stdout.strip().split("\n")[1:]:
                parts = line.split()
                if len(parts) >= 3:
                    drive = parts[0]
                    try:
                        free = int(parts[2]) if parts[2].isdigit() else 0
                        total = int(parts[3]) if len(parts) > 3 and parts[3].isdigit() else 0
                        if total > 0:
                            used_pct = ((total - free) / total) * 100
                            disks.append({
                                "Drive": drive,
                                "Total": f"{total / (1024**3):.0f} GB",
                                "Free": f"{free / (1024**3):.0f} GB",
                                "Used": f"{used_pct:.0f}%",
                            })
                    except:
                        pass
        except:
            pass
    else:
        try:
            stat = os.statvfs("/")
            total = stat.f_blocks * stat.f_frsize
            free = stat.f_bavail * stat.f_frsize
            used_pct = ((total - free) / total) * 100
            disks.append({
                "Drive": "/",
                "Total": f"{total / (1024**3):.0f} GB",
                "Free": f"{free / (1024**3):.0f} GB",
                "Used": f"{used_pct:.0f}%",
            })
        except:
            pass
    
    return disks


def get_network_info():
    """Get network information."""
    info = {}
    
    try:
        info["Hostname"] = socket.gethostname()
        info["Local IP"] = socket.gethostbyname(socket.gethostname())
    except:
        pass
    
    # Get public IP
    try:
        import urllib.request
        info["Public IP"] = urllib.request.urlopen("https://api.ipify.org", timeout=5).read().decode()
    except:
        info["Public IP"] = "N/A (no internet)"
    
    # Get MAC address
    if sys.platform == "win32":
        try:
            result = subprocess.run(["getmac"], capture_output=True, text=True)
            for line in result.stdout.split("\n"):
                if "-" in line and "Disconnected" not in line:
                    mac = line.split()[0]
                    info["MAC Address"] = mac
                    break
        except:
            pass
    
    return info


def get_gpu_info():
    """Get GPU information."""
    gpus = []
    
    if sys.platform == "win32":
        try:
            result = subprocess.run(
                ["wmic", "path", "win32_VideoController", "get", "Name"],
                capture_output=True, text=True
            )
            for line in result.stdout.strip().split("\n")[1:]:
                name = line.strip()
                if name:
                    gpus.append(name)
        except:
            pass
    
    elif sys.platform == "linux":
        try:
            result = subprocess.run(["lspci"], capture_output=True, text=True)
            for line in result.stdout.split("\n"):
                if "VGA" in line or "3D" in line:
                    gpus.append(line.split(": ")[-1])
        except:
            pass
    
    return gpus


def display_all():
    """Display all system information."""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║   💻 System Information Tool                                 ║
    ║   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    
    # OS
    print("  🖥️  OPERATING SYSTEM")
    print("  " + "─" * 50)
    for key, val in get_os_info().items():
        print(f"  {key:<20} {val}")
    
    # CPU
    print("\n  ⚡ CPU")
    print("  " + "─" * 50)
    for key, val in get_cpu_info().items():
        print(f"  {key:<20} {val}")
    
    # RAM
    print("\n  🧠 MEMORY")
    print("  " + "─" * 50)
    ram = get_ram_info()
    for key, val in ram.items():
        print(f"  {key:<20} {val}")
    
    # Disk
    print("\n  💾 STORAGE")
    print("  " + "─" * 50)
    disks = get_disk_info()
    for disk in disks:
        print(f"  {disk['Drive']:<8} Total: {disk['Total']:<10} Free: {disk['Free']:<10} Used: {disk['Used']}")
    
    # GPU
    print("\n  🎮 GPU")
    print("  " + "─" * 50)
    gpus = get_gpu_info()
    for gpu in gpus:
        print(f"  {gpu}")
    if not gpus:
        print("  N/A")
    
    # Network
    print("\n  🌐 NETWORK")
    print("  " + "─" * 50)
    for key, val in get_network_info().items():
        print(f"  {key:<20} {val}")
    
    print("\n  " + "═" * 50)
    print(f"  📅 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("  " + "═" * 50)
    
    # Export option
    print("\n  [1] Export to JSON  [2] Exit")
    choice = input("  Select: ").strip()
    
    if choice == "1":
        data = {
            "timestamp": datetime.now().isoformat(),
            "os": get_os_info(),
            "cpu": get_cpu_info(),
            "ram": get_ram_info(),
            "disks": get_disk_info(),
            "gpu": get_gpu_info(),
            "network": get_network_info(),
        }
        filename = f"system_info_{datetime.now().strftime('%Y%m%d')}.json"
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"\n  ✅ Saved to {filename}")
    
    input("\n  Press Enter to exit...")


if __name__ == "__main__":
    display_all()

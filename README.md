# 💻 System Information Tool

Display detailed system information in a beautiful terminal dashboard. Shows OS, CPU, RAM, disk, GPU, and network info. Zero dependencies — pure Python.

![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20Linux%20|%20Mac-green)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

## 📸 Screenshot

<p align="center">
  <img src="images/menu.png" width="700" alt="System Info">
</p>

## ✨ Features

- 🖥️ **OS Info** — System, version, architecture, hostname
- ⚡ **CPU** — Model, cores, clock speed
- 🧠 **RAM** — Total and available memory
- 💾 **Disk** — All drives with usage percentage
- 🎮 **GPU** — Graphics card model
- 🌐 **Network** — Local IP, public IP, MAC address
- 📁 **Export** — Save to JSON
- 🚀 **Zero Dependencies** — Pure Python
- 🖥️ **Cross-Platform** — Windows, Linux, macOS

## 🚀 Usage

```bash
git clone https://github.com/yourusername/system-info-python.git
cd system-info-python
python main.py
```

**Windows:** Double-click `START.bat`

## 📊 Example Output

```
  🖥️  OPERATING SYSTEM
  ──────────────────────────────────────────────────
  System               Windows
  OS                   Windows-10-10.0.22631-SP0
  Architecture         AMD64
  Hostname             DESKTOP-ABC123

  ⚡ CPU
  ──────────────────────────────────────────────────
  Processor            Intel Core i7-12700K
  Cores (Physical)     12
  Cores (Logical)      20
  Max Speed            3.60 GHz

  🧠 MEMORY
  ──────────────────────────────────────────────────
  Total RAM            32.0 GB
  Free RAM             18.4 GB

  💾 STORAGE
  ──────────────────────────────────────────────────
  C:       Total: 512 GB    Free: 234 GB    Used: 54%
  D:       Total: 1000 GB   Free: 650 GB    Used: 35%

  🎮 GPU
  ──────────────────────────────────────────────────
  NVIDIA GeForce RTX 4070

  🌐 NETWORK
  ──────────────────────────────────────────────────
  Local IP             192.168.1.10
  Public IP            85.123.45.67
  MAC Address          AA-BB-CC-DD-EE-FF
```

## 📁 Project Structure

```
system-info-python/
├── main.py         # Main script
├── START.bat       # Windows launcher
└── images/         # Screenshots
```

## 📄 License

MIT License

## ⭐ Star This Repo

If useful, give it a ⭐!

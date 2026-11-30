# 🖥️ Linux System Manager

A Python-based Linux System Monitoring Application that provides real-time system resource monitoring through both a Command Line Interface (CLI) and a Graphical User Interface (GUI).

Built using Python, Tkinter and psutil, this project helps monitor CPU, RAM, disk, network activity, running processes and overall system health.

## 🚀 Features

### 1. Command Line Interface (CLI)
- Interactive terminal menu
- CPU, RAM and Disk information
- Network information
- System information
- Live system monitoring
- Process monitoring
- Process search using PID or process name
- System health check
- JSON report generation

### 2. Graphical User Interface (GUI)
- Modern dark-themed dashboard
- CPU, RAM and Disk usage cards
- Live resource usage progress bars
- Real-time CPU, RAM and Disk monitoring charts
- Dynamic color-coded system status indicator
- Automatic NORMAL, WARNING and CRITICAL status detection
- System information panel
- Running process counter
- Automatic dashboard refresh
- Last Updated timestamp
- Manual dashboard refresh
- Dedicated information windows
- Process monitoring and search
- System health checker
- JSON report generation with multiple-click protection
- Background report generation using threading

### 3. CPU Monitoring
- CPU usage percentage
- Physical and logical CPU cores
- CPU frequency
- CPU usage status

### 4. RAM Monitoring
- Total RAM
- Used RAM
- Available RAM
- RAM usage percentage
- Memory warnings

### 5. Disk Monitoring
- Total disk space
- Used disk space
- Free disk space
- Disk usage percentage
- Disk status

### 6. Network Monitoring
- Network interfaces
- IP addresses
- MAC addresses
- Data sent and received

### 7. Process Monitoring
- Running process list
- Process ID (PID)
- Process name
- Process username
- RAM usage percentage
- Top processes sorted by RAM usage

### 8. System Health Check
- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- NORMAL, WARNING and CRITICAL status
- Resource warnings and critical alerts

### 9. Dynamic System Status Indicator
- Automatically monitors CPU, RAM and Disk usage
- Updates system status every second
- Green indicator for NORMAL status
- Yellow indicator for WARNING status
- Red indicator for CRITICAL status
- WARNING threshold: 80% resource usage
- CRITICAL threshold: 90% resource usage

### 10. JSON Report Generator
- Generate system monitoring reports
- Export system information in JSON format
- Save reports inside the reports directory
- Background report generation
- Prevent multiple clicks during report generation
- Success and error notifications

## 📸 Application Screenshot

### GUI Dashboard

![Linux System Manager Dashboard](screenshots/dashboard.png)

## 🛠️ Technologies Used

- Python 3
- psutil – System and process monitoring
- Tkinter – Graphical User Interface
- ttk – GUI widgets and progress bars
- Matplotlib – System monitoring charts
- Linux (Ubuntu on WSL2)
- Git and GitHub

## 📁 Project Structure

```text
system-manager/
│
├── app.py
├── main.py
├── gui.py
├── system-info.py
├── README.md
├── .gitignore
│
├── modules/
│   ├── cpu.py
│   ├── memory.py
│   ├── disk.py
│   ├── network.py
│   ├── system.py
│   ├── live.py
│   ├── process.py
│   ├── search.py
│   ├── report.py
│   └── health.py
│
└── reports/
    └── Generated JSON reports
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Jashan-khass/linux-project.git
```

### 2. Navigate to the project directory

```bash
cd linux-project
```

### 3. Install dependencies

On Ubuntu:

```bash
sudo apt update
sudo apt install python3-psutil python3-tk python3-matplotlib -y
```

## ▶️ How to Run

Start the application launcher:

```bash
python3 app.py
```

Choose your preferred mode:

1. Command Line Interface (CLI)
2. Graphical User Interface (GUI)
3. Exit

You can also run the CLI or GUI separately:

**Run CLI:**

```bash
python3 main.py
```

**Run GUI:**

```bash
python3 gui.py
```

## 🎯 Learning Objectives

- Python programming
- Linux system administration
- System resource monitoring
- Process management and searching
- GUI development using Tkinter
- Data visualization using Matplotlib
- Multithreading in Python
- Modular Python programming
- JSON report generation
- Git and GitHub version control

## 🔮 Future Improvements

- Network speed monitoring
- Advanced process management
- System notifications
- Improved dashboard customization
- Additional report formats
- Configurable monitoring thresholds

## 👨‍💻 Author

**Jashanpreet Kaur**

GitHub: [@Jashan-khass](https://github.com/Jashan-khass)

Project Repository: [Linux System Manager](https://github.com/Jashan-khass/linux-project)

---

⭐ If you find this project interesting, feel free to explore the repository!

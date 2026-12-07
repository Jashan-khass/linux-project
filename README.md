# 🖥️ Linux System Manager

A Python-based Linux System Monitoring Application that provides real-time system resource monitoring through both a Command Line Interface (CLI) and a modern Graphical User Interface (GUI).

Built using Python, Tkinter, psutil, and Matplotlib, this project helps monitor CPU, RAM, disk, network activity, running processes, and overall system health.

## 🚀 Features

### 1. Command Line Interface (CLI)

- Interactive terminal menu
- CPU, RAM, and Disk information
- Network information
- System information
- Live system monitoring
- Process monitoring
- Process search using PID or process name
- System health check
- JSON report generation

### 2. Graphical User Interface (GUI)

- Modern dashboard with sidebar navigation
- Dark Mode and Light Mode themes
- CPU, RAM, and Disk usage cards
- Live resource usage progress bars
- Real-time CPU, RAM, and Disk monitoring charts
- Dynamic color-coded system status indicator
- System information panel
- Running process counter
- Automatic dashboard refresh
- Last Updated timestamp
- Manual dashboard refresh
- Dedicated monitoring pages
- Integrated System Tools navigation
- Process monitoring and search pages
- System health monitoring page
- JSON report generation
- Background report generation using threading
- Multiple-click protection during report generation

### 3. CPU Monitoring

- CPU usage percentage
- Physical CPU cores
- Logical CPU cores
- CPU frequency
- Dedicated CPU monitoring page
- CPU usage visualization

### 4. RAM Monitoring

- Total RAM
- Used RAM
- Available RAM
- RAM usage percentage
- Memory warnings
- Dedicated RAM monitoring page

### 5. Disk Monitoring

- Total disk space
- Used disk space
- Free disk space
- Disk usage percentage
- Disk status
- Dedicated Disk monitoring page

### 6. Network Monitoring

- Network interfaces
- IP addresses
- MAC addresses
- Data sent and received
- Dedicated Network monitoring page

### 7. Process Monitoring

- Running process list
- Process ID (PID)
- Process name
- Process username
- RAM usage percentage
- Top processes sorted by RAM usage
- Dedicated Process Monitoring page

### 8. Process Search

- Search processes by name
- Search processes using PID
- Display matching process details
- Dedicated Process Search page

### 9. System Health Check

- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- NORMAL, WARNING, and CRITICAL status
- Resource warnings and critical alerts
- Dedicated System Health page

### 10. Dynamic System Status Indicator

- Automatically monitors CPU, RAM, and Disk usage
- Updates system status every second
- Green indicator for NORMAL status
- Yellow indicator for WARNING status
- Red indicator for CRITICAL status
- WARNING threshold: 80% resource usage
- CRITICAL threshold: 90% resource usage

### 11. JSON Report Generator

- Generate system monitoring reports
- Export system information in JSON format
- Save reports inside the reports directory
- Background report generation
- Prevent multiple clicks during report generation
- Success and error notifications

### 12. GitHub Repository Integration

- Display GitHub repository information
- Show repository name and description
- Display stars and forks
- View recent repository commits
- View repository issues
- View contributors
- Refresh GitHub repository data
- Open repository-related links

## 📸 Application Screenshot

### GUI Dashboard

[Linux System Manager Dashboard](https://github.com/Jashan-khass/linux-project/blob/main/screenshots/dashboard.png)

[View Full-Size Screenshot](https://github.com/Jashan-khass/linux-project/raw/main/screenshots/dashboard.png)

## 🛠️ Technologies Used

- **Python 3** – Application development
- **psutil** – System and process monitoring
- **Tkinter** – Graphical User Interface
- **ttk** – GUI widgets and progress bars
- **Matplotlib** – Real-time system monitoring charts
- **Requests** – API communication
- **GitHub REST API** – Repository information and activity
- **Linux (Ubuntu on WSL2)** – Development and testing environment
- **Git and GitHub** – Version control and project hosting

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
├── github_api/
│   └── GitHub API integration files
│
├── screenshots/
│   └── dashboard.png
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

### 3. Update Ubuntu packages

```bash
sudo apt update
```

### 4. Install dependencies

```bash
sudo apt install python3 python3-psutil python3-tk python3-matplotlib python3-requests -y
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

You can also run the CLI or GUI separately.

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
- Dark and Light theme implementation
- Data visualization using Matplotlib
- Multithreading in Python
- Modular Python programming
- REST API integration
- GitHub API integration
- JSON report generation
- Git and GitHub version control

## 🔮 Future Improvements

- Network speed monitoring
- Advanced process management
- System notifications
- Improved dashboard customization
- Additional report formats
- Configurable monitoring thresholds
- Historical system performance reports
- More advanced GitHub analytics

## 👨‍💻 Author

**Jashanpreet Kaur**

GitHub: [@Jashan-khass](https://github.com/Jashan-khass)

Project Repository: [Linux System Manager](https://github.com/Jashan-khass/linux-project)

---

⭐ If you find this project interesting, feel free to explore the repository!

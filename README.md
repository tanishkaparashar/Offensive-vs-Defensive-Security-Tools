                                    ⚠️ Disclaimer
                                    
This project is developed strictly for educational and research purposes only as part of an academic cybersecurity assignment. All offensive tools and defensive solutions demonstrated here were created and tested solely within an isolated lab environment with proper authorization and safeguards in place.

Unauthorized use of the included scripts, tools, or methods on systems without explicit consent is strictly prohibited and likely illegal. The authors and contributors accept no responsibility or liability for any misuse or damage resulting from use of this code outside the approved lab/testing context.

Use of these materials implies that you understand and agree to abide by all relevant legal, ethical, and institutional guidelines relating to cybersecurity testing and responsible disclosure practices.

---------------------------------------------------------------------------------------------

# 🛡️ Offensive vs Defensive Security Project
**The Cyber Avengers**

A real-time keylogger detection and mitigation system demonstrating offensive security techniques and defensive countermeasures.

---

## 📋 Project Overview

This project implements a practical demonstration of offensive and defensive security concepts through:
- **Offensive Tool**: Educational keylogger with silent credential capture
- **Defensive Tool**: Real-time detection system with automatic threat termination

### 🎯 Objectives
- Demonstrate hands-on offensive security tool development
- Build practical defensive solutions for threat detection
- Showcase real-time monitoring and automated mitigation
- Provide reproducible code with comprehensive documentation

---

## 👥 Team Structure

### Offensive Team
- **Abhishek Raj** - Keylogger Development Lead
- **Dev Kumar** - Code Implementation & Testing
- **Riya Tomar** - Documentation & UI Design

### Defensive Team
- **Abhay Pratap Singh** - Detection System Lead
- **Shritika** - Real-time Monitoring & Analysis
- **Tanishka Parashar** - Auto-Termination & Mitigation

---

## 🏗️ Architecture

### Offensive Tool (Keylogger)
```
┌─────────────────────────────────┐
│   Educational Keylogger         │
├─────────────────────────────────┤
│ -  Silent credential capture     │
│ -  Input validation engine       │
│ -  Timestamp logging             │
│ -  File-based storage            │
└─────────────────────────────────┘
```

### Defensive Tool (Detector)
```
┌─────────────────────────────────┐
│   Real-Time Detector            │
├─────────────────────────────────┤
│ -  Continuous file monitoring    │
│ -  Pattern analysis engine       │
│ -  Threat classification         │
│ -  Auto-termination system       │
└─────────────────────────────────┘
```

---

## 🚀 Features

### Offensive Capabilities
- ✅ Silent credential capture (no user feedback)
- ✅ Real-time validation (alphanumeric usernames, restricted password chars)
- ✅ Structured logging with timestamps
- ✅ Professional terminal UI with ANSI colors

### Defensive Capabilities
- ✅ Real-time log file monitoring (2-second intervals)
- ✅ Content-based threat analysis
- ✅ Automatic process termination on suspicious activity
- ✅ Malicious file deletion
- ✅ Continuous monitoring after threat neutralization

---

## 💻 Technical Stack

- **Language**: Python 3.x
- **Libraries**: 
  - `psutil` - Process monitoring
  - `re` - Pattern matching
  - `datetime` - Timestamp management
- **Platform**: Ubuntu/Linux (tested on Arch Linux & Kali Linux)
- **Environment**: Isolated lab setup

---

## 📦 Installation

### Prerequisites
```
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Setup
```
# Clone repository
git clone <your-repo-url>
cd offensive-defensive-security

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install psutil
```

---

## 🎮 Usage

### Terminal 1: Start Defensive Monitor
```
cd offensive-defensive-security
source venv/bin/activate
sudo python defensive/detector.py
```

### Terminal 2: Run Offensive Keylogger
```
cd offensive-defensive-security
source venv/bin/activate
python offensive/keylogger.py
```

### Test Scenarios

**Scenario 1: Clean Credentials**
```
Username: admin123
Password: test1234
Result: ✅ Detected as CLEAN by defender
```

**Scenario 2: Suspicious Activity**
```
Username: admin'OR'1=1
Password: pass.123
Result: ⚠️ Detected as SUSPICIOUS → Auto-terminated!
```

---

## 🔒 Security Features

### Input Validation Rules

**Username Validation:**
- Only alphanumeric characters allowed (`a-z`, `A-Z`, `0-9`)
- Special characters flagged as suspicious

**Password Validation:**
- Forbidden characters: `. ' " \``
- Detection of SQL injection patterns

### Detection Criteria
- Non-alphanumeric characters in username
- Quotes or dots in password
- Pattern matching for common attack vectors

---

## 📁 Project Structure

```
offensive-defensive-security/
├── offensive/
│   └── keylogger.py          # Offensive tool
├── defensive/
│   └── detector.py           # Defensive tool
├── venv/                     # Virtual environment
├── README.md                 # This file
├── CyberAvengers-Teams.txt   # Team details
└── requirements.txt          # Python dependencies
```

---

## 🎯 How It Works

### Step 1: Offensive Tool Execution
1. User runs keylogger in Terminal 2
2. Keylogger prompts for username/password
3. Input is validated silently (no feedback to user)
4. Credentials logged to `keystrokes.log` with status markers

### Step 2: Real-Time Detection
1. Defensive tool monitors `keystrokes.log` every 2 seconds
2. Analyzes latest entry for suspicious patterns
3. Classifies as CLEAN or SUSPICIOUS

### Step 3: Automatic Mitigation
1. If SUSPICIOUS detected:
   - Finds keylogger process by PID
   - Terminates process immediately
   - Deletes malicious log file
   - Resumes monitoring for new threats

---

## 🧪 Testing

### Test Case 1: Clean Entry
```
Input: username="john123", password="mypass"
Expected: Green box showing "✓ CLEAN"
Actual: Pass ✅
```

### Test Case 2: SQL Injection
```
Input: username="admin'OR'1=1", password="test"
Expected: Red alert + auto-termination
Actual: Pass ✅
```

### Test Case 3: Continuous Monitoring
```
1. Run defensive first
2. Run offensive → enter suspicious → terminated
3. Run offensive again → still detects new threats
Expected: Multiple threat cycles handled
Actual: Pass ✅
```

---

## 📸 Screenshots

*(Add your screenshots here showing both tools in action)*

---

## ⚠️ Disclaimer

**EDUCATIONAL PURPOSE ONLY**

This project is developed for educational purposes as part of a cybersecurity course assignment. The tools demonstrated should **ONLY** be used in:
- Isolated lab environments
- With proper authorization
- For learning and research purposes

**Unauthorized use of these tools on systems you don't own or have permission to test is illegal and unethical.**

---

## 🛠️ Troubleshooting

### Issue: "Permission denied" when running detector
**Solution:** Run with sudo: `sudo python defensive/detector.py`

### Issue: Process not being terminated
**Solution:** Ensure running defensive tool with sudo privileges

### Issue: Log file not detected
**Solution:** Ensure both tools running in same directory

---

## 🔮 Future Enhancements

- [ ] Add encrypted log storage
- [ ] Implement network-based detection
- [ ] Add machine learning for pattern recognition
- [ ] Create GUI dashboard for monitoring
- [ ] Support for multiple simultaneous threats

---

## 📚 References

- OWASP Top 10 Security Risks
- Python psutil Documentation
- Linux Process Management
- Security Best Practices for Python Applications

---

## 📄 License

This project is created for educational purposes as part of an academic assignment.

---

## 🤝 Acknowledgments

Special thanks to **The Cyber Avengers** team for their collaborative effort in developing this security demonstration project.

---

**Project Date:** October 2025  
**Course:** Offensive vs Defensive Security  
**Institution:** [GLA UNIVERSITY MATHURA]
**Save**: Ctrl+O, Enter, Ctrl+X
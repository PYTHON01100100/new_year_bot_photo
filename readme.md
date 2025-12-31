# Twitter Auto Post Bot (Linux Server)

This project runs a **Python Twitter/X bot** that waits until a specific time (Saudi time) and posts a tweet **with an image**, even if you **log out of the server**.

The script is designed to work on:
- **Fedora**
- **Alibaba Cloud Linux**
- **Ubuntu / Debian-based systems**

---

## 1. Prerequisites

### Supported OS
- Fedora 38+
- Alibaba Cloud Linux 3
- Ubuntu 20.04 / 22.04+

### Required packages
- git
- python3
- pip

---

## 2. Install Git & Python

### Fedora / Alibaba Cloud Linux (dnf)
```bash
sudo dnf update -y
sudo dnf install -y git python3 python3-pip
```

### Ubuntu / Debian (apt)
```bash
sudo apt update
sudo apt install -y git python3 python3-pip
```

Verify installation:
```bash
git --version
python3 --version
pip3 --version
```

---

## 3. Clone the Repository

```bash
git clone https://github.com/PYTHON01100100/new_year_bot_photo.git
cd new_year_bot_photo

```

---

## 4. Install Python Dependencies

Create `requirements.txt` if not present:
```txt
tweepy
pytz
```

Install dependencies:
```bash
pip3 install --user -r requirements.txt
```

---

## 5. Configure the Script

Open the Python file:
```bash
nano new_year_bot_photo.py
```

Add your Twitter/X API credentials:
```python
API_KEY = ""
API_SECRET = ""
ACCESS_TOKEN = ""
ACCESS_SECRET = ""
```

Make sure the image file exists in the same directory:
```bash
ls ex2.jpg
```

---

## 6. Test the Script (Foreground)

```bash
python3 new_year_bot_photo.py
```

If authentication is correct, you should see:
```text
Authentication successful
Waiting XXX seconds to post
```

---

## 7. Run in Background (Keeps Working After Logout)

### Option A: Using `nohup` (Simple & Recommended)

```bash
nohup python3 new_year_bot_photo.py > bot.log 2>&1 &
```

Check process:
```bash
ps aux | grep new_year_bot_photo.py
```

View logs:
```bash
tail -f bot.log
```

You can now **log out safely**.

---

### Option B: Using `screen` (Interactive)

Install screen if missing:
```bash
sudo dnf install -y screen   # Fedora
sudo apt install -y screen   # Ubuntu
```

Start session:
```bash
screen -S twitter-bot
python3 new_year_bot_photo.py
```

Detach:
```text
Ctrl + A then D
```

Reattach later:
```bash
screen -r twitter-bot
```

---

### Option C: Using `tmux` (Advanced)

```bash
sudo dnf install -y tmux   # Fedora
sudo apt install -y tmux   # Ubuntu
```

```bash
tmux new -s twitter-bot
python3 new_year_bot_photo.py
```

Detach:
```text
Ctrl + B then D
```

---

## 8. Stop the Bot

```bash
ps aux | grep new_year_bot_photo.py
kill <PID>
```

---

## 9. Notes

- Timezone is fixed to **Asia/Riyadh**
- Script uses **Twitter API v2 for tweeting** and **v1.1 for media upload**
- Works on **cloud servers (ECS, EC2, VPS)**

---

## 10. Security Tips

- ❌ Never commit API keys to GitHub
- ✅ Use `.gitignore` if needed
- ✅ Rotate keys after use

---

## 11. Reference Script

Main script used:
- `new_year_bot_photo.py` fileciteturn0file0

---

Happy automating 🚀


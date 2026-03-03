# 🚀 Run on Raspberry Pi - Step by Step

## Your Pi Information
- **IP Address:** `10.21.21.211`
- **Username:** `pi`
- **Project Location:** `/home/pi/Zenith_rovote/`

---

## ✅ Step 1: Connect to Pi via SSH

From Windows PowerShell:
```powershell
ssh pi@10.21.21.211
# Enter password when prompted
```

---

## ✅ Step 2: Create Project Directory

```bash
mkdir -p ~/Zenith_rovote
cd ~/Zenith_rovote
```

---

## ✅ Step 3: Transfer Files (Alternative Method)

If SCP doesn't work, use this alternative on **Windows**:

```powershell
# Option A: Copy to USB drive, then move on Pi
# Option B: Use WinSCP GUI tool
# Option C: Git clone (if project is on GitHub)
git clone https://github.com/your-username/zenith-rovote.git

# Or copy files manually one by one:
scp C:\Zenith_rovote\requirements.txt pi@10.21.21.211:/home/pi/Zenith_rovote/
scp C:\Zenith_rovote\run.py pi@10.21.21.211:/home/pi/Zenith_rovote/
scp C:\Zenith_rovote\.env pi@10.21.21.211:/home/pi/Zenith_rovote/
```

---

## ✅ Step 4: Update System (On Pi)

```bash
sudo apt update
sudo apt upgrade -y
```

---

## ✅ Step 5: Install Python & Dependencies (On Pi)

```bash
# Install Python
sudo apt install -y python3 python3-pip python3-venv

# Install system libs
sudo apt install -y libatlas-base-dev libjasper-dev libtiff5
sudo apt install -y libharfbuzz0b libwebpf7

# Camera support
sudo apt install -y libcamera-tools

# Audio support
sudo apt install -y alsa-utils pulseaudio
```

---

## ✅ Step 6: Create Virtual Environment (On Pi)

```bash
cd ~/Zenith_rovote

# Create venv
python3 -m venv venv

# Activate
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel
```

---

## ✅ Step 7: Install ML Packages (On Pi)

**⚠️ This takes 15-20 minutes, be patient!**

```bash
# Install in order (important!)
pip install numpy
pip install opencv-python
pip install tensorflow

# Install remaining packages
pip install -r requirements.txt --no-cache-dir
```

---

## ✅ Step 8: Verify .env Configuration

```bash
cat .env
```

Should show:
```
OPENAI_API_KEY=sk-...your-key-here...
```

If not, edit it:
```bash
nano .env
# Add your OpenAI API key
# Ctrl+X → Y → Enter to save
```

---

## ✅ Step 9: Test Camera

```bash
python3 -c "import cv2; cap = cv2.VideoCapture(0); print('✓ Camera OK' if cap.isOpened() else '✗ Camera FAILED')"
```

---

## ✅ Step 10: Start the Server

```bash
# Make sure venv is activated
source venv/bin/activate

# Start Flask
python3 run.py
```

You should see:
```
[OK] Face detector initialized
[OK] DeepFace emotion detector initialized
[OK] Whisper model initialized
Running on http://127.0.0.1:5000
```

---

## ✅ Step 11: Access from Browser

From **any device on your network**:
```
http://10.21.21.211:5000
```

---

## 📋 Quick Checklist

- [ ] SSH connected to Pi
- [ ] Project directory created
- [ ] Files transferred to `/home/pi/Zenith_rovote/`
- [ ] System updated (`apt update` + `apt upgrade`)
- [ ] Python 3 installed
- [ ] Virtual environment created
- [ ] Python packages installed (numpy, opencv, tensorflow, requirements.txt)
- [ ] `.env` has OpenAI API key
- [ ] Camera test passes
- [ ] Flask server starts without errors
- [ ] Web UI accessible from http://10.21.21.211:5000

---

## 🎯 If Something Goes Wrong

### Camera Not Found:
```bash
ls /dev/video*
# Should show /dev/video0
```

### Out of Memory During Installation:
```bash
# Reduce cache:
pip install numpy --no-cache-dir

# Or install on desktop first, transfer wheels
```

### Permission Denied:
```bash
sudo chown -R pi:pi ~/Zenith_rovote
```

### Port Already in Use:
```bash
# Kill existing process
sudo lsof -i :5000
sudo kill -9 <PID>
```

---

## 🎬 Test The Full Flow

1. **Open** http://10.21.21.211:5000 in browser
2. **Click** "Start Camera"
3. **Point face** at USB camera
4. **Click** "Start Recording"
5. **Say something** into microphone
6. **Click** "Generate AI Response"
7. **Listen** to speaker for response

---

## 📊 Expected Output

```
Camera: ✓ Working
Emotion: Happy (92%)
Speech: "You look great!"
Audio: Playing through speaker
```

---

## 🚀 What's Next?

After everything works:

1. **Enable auto-start on boot:**
   ```bash
   sudo systemctl enable emotion-bot.service
   ```

2. **Add OLED display** (if you have one):
   - Connect to I2C pins
   - Edit `backend/app.py` line 43:
     ```python
     oled_display = OLEDDisplay(debug=False)
     ```

3. **Keep server running:**
   ```bash
   nohup python3 run.py > server.log 2>&1 &
   ```

---

**You now have a fully functional Emotion-Aware AI on Raspberry Pi! 🎉**

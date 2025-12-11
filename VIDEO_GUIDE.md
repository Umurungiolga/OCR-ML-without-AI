# 🎥 Video Demonstration Guide - Quick & Easy!

## ⚡ Quick Start (5 minutes to record!)

### Step 1: Install Tesseract OCR (REQUIRED - Do this first!)

**Windows:**
1. Go to: https://github.com/UB-Mannheim/tesseract/wiki
2. Download the Windows installer (tesseract-ocr-w64-setup-5.x.x.exe)
3. Run the installer
4. **IMPORTANT:** Install to default location: `C:\Program Files\Tesseract-OCR`
5. The app will auto-detect it!

**Alternative:** If you already have Tesseract installed elsewhere, the code will try to find it automatically.

---

### Step 2: Install Python Dependencies

Open PowerShell or Command Prompt in this folder:

```bash
pip install -r requirements.txt
```

**OR** just double-click `setup.bat` (Windows)

---

### Step 3: Prepare a Test Image

Find or create an image with **clear printed text**:
- A book page
- A document screenshot
- A sign or poster photo
- A printed page from a PDF

**Save it somewhere easy to access** (Desktop is fine!)

---

### Step 4: Record Your Video (20-40 seconds)

#### Option A: Windows Built-in Recorder (Easiest!)

1. **Start Recording:**
   - Press `Windows Key + G` to open Game Bar
   - Click the **Record** button (or press `Windows Key + Alt + R`)
   - OR use `Windows Key + Alt + R` directly

2. **Run the App:**
   ```bash
   python ocr_scanner.py
   ```
   OR double-click `run.bat`

3. **Record This Sequence (20-40 seconds total):**
   
   **Timeline:**
   - **[0-2 sec]** Show GUI window opening
   - **[2-5 sec]** Click "Load Image" button → Select your test image
   - **[5-7 sec]** Image appears in the window (pause briefly)
   - **[7-9 sec]** Click the green "Run OCR" button
   - **[9-12 sec]** Show extracted text appearing in the right panel (zoom in if needed)
   - **[12-15 sec]** Click "Toggle Text Overlay" button → Show green boxes on detected text
   - **[15-20 sec]** (Optional) Show ROI selection: Click and drag on image to select a region, then click "Run OCR" again
   - **[20-25 sec]** Show the final result with text displayed

4. **Stop Recording:**
   - Press `Windows Key + Alt + R` again
   - OR click Stop in Game Bar
   - Video saves to: `C:\Users\YourName\Videos\Captures\`

#### Option B: OBS Studio (Free, More Control)

1. Download OBS Studio: https://obsproject.com/
2. Install and open OBS
3. Add "Display Capture" source
4. Click "Start Recording"
5. Follow the same sequence as above
6. Click "Stop Recording" when done

#### Option C: Other Screen Recorders

- **ShareX** (Free, Windows)
- **Camtasia** (Paid, professional)
- **Bandicam** (Free/Paid)

---

### Step 5: Edit Your Video (Optional but Recommended)

**Quick Tips:**
- Trim to exactly 20-40 seconds
- Add text overlay with your name/assignment info (optional)
- Ensure GUI and text are clearly visible
- Remove any unnecessary parts

**Free Video Editors:**
- **Windows Video Editor** (Built-in, Windows 10/11)
- **DaVinci Resolve** (Free, professional)
- **Shotcut** (Free, open-source)

---

## 📋 Video Checklist

Before submitting, make sure your video shows:

✅ **GUI window is visible and running**
✅ **Image loading** (clicking "Load Image" and selecting file)
✅ **OCR working** (clicking "Run OCR" button)
✅ **Extracted text displayed** in the right panel (clearly visible!)
✅ **Text overlay** (green boxes showing detected text) - Optional but recommended
✅ **Total length: 20-40 seconds**

---

## 🎬 Sample Script (What to Say/Show)

**If adding narration or text overlay:**

1. "This is my OCR Scanner application built with PyQt5 and PyTesseract."
2. "I'll load an image with printed text..."
3. "Now I'll run OCR to extract the text..."
4. "The extracted text appears here in the right panel."
5. "I can toggle the overlay to see where text was detected..."
6. "The application also supports ROI selection for focused OCR."

**OR just show the actions without narration - that's fine too!**

---

## 🚀 Quick Test Before Recording

1. Run the app: `python ocr_scanner.py`
2. Load a test image
3. Click "Run OCR"
4. Verify text appears in the right panel
5. Click "Toggle Text Overlay" to see green boxes
6. If everything works, you're ready to record!

---

## ❌ Troubleshooting

**Problem: "TesseractNotFoundError"**
- Solution: Install Tesseract OCR (see Step 1 above)
- Make sure it's in: `C:\Program Files\Tesseract-OCR\tesseract.exe`

**Problem: Camera not working**
- Solution: This is OK! You can just use "Load Image" instead
- The assignment doesn't require camera - it's optional

**Problem: Poor OCR results**
- Solution: Use a high-quality image with clear, printed text
- Try selecting a smaller ROI (region of interest)
- Ensure good contrast between text and background

**Problem: App won't start**
- Solution: Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

---

## 📤 Final Steps

1. ✅ Video is 20-40 seconds
2. ✅ Shows GUI running
3. ✅ Shows OCR working on at least one image
4. ✅ Extracted text is clearly visible
5. ✅ Video is saved and ready to upload

**You're done! Good luck! 🎉**


# AI Without ML - Printed Text Scanner GUI

A comprehensive GUI-based printed text scanner application built with PyQt5 and PyTesseract for OCR (Optical Character Recognition).

## Features

✅ **GUI Interface** - Modern PyQt5-based user interface  
✅ **Image Loading** - Load images from file system  
✅ **Live Camera Input** - Real-time camera feed with frame capture  
✅ **ROI Selection** - Select region of interest for focused OCR  
✅ **OCR Processing** - Extract text using PyTesseract with preprocessing  
✅ **Text Display** - Clear display of extracted text  
✅ **Overlay Preview** - Visual overlay showing detected text on image  

## Prerequisites

### 1. Install Tesseract OCR

**Windows:**
- Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
- Install Tesseract OCR (default location: `C:\Program Files\Tesseract-OCR`)
- Add Tesseract to PATH or configure the path in the code if needed

**macOS:**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note:** If you encounter issues with PyTesseract finding Tesseract, you may need to set the path explicitly. On Windows, you might need to add this to your code:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## 🚀 Quick Start Guide

### ⚡ Fastest Way (Windows):

1. **Install Tesseract OCR:**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install to default location: `C:\Program Files\Tesseract-OCR`

2. **Double-click `setup.bat`** to install Python dependencies

3. **Double-click `run.bat`** to start the application!

### 📝 Manual Setup:

### Step 1: Install Tesseract OCR (REQUIRED)

**Windows (Easiest):**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (choose default location: `C:\Program Files\Tesseract-OCR`)
3. The application will auto-detect it!

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Step 2: Install Python Dependencies

Open PowerShell or Command Prompt in this folder and run:
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python ocr_scanner.py
```

**OR** double-click `run.bat` (Windows)

The GUI window should open!

## How to Use the Application

1. **Load Image:** 
   - Click "Load Image" button
   - Select any image file (PNG, JPG, etc.) with text

2. **OR Use Camera:**
   - Click "Start Camera" to activate live feed
   - Position text in front of camera
   - Click "Capture Frame" to capture the image
   - Click "Stop Camera" when done

3. **Select ROI (Optional):**
   - Click and drag on the image to select a specific region
   - Only that region will be processed by OCR

4. **Run OCR:**
   - Click the green "Run OCR" button
   - Extracted text will appear in the right panel

5. **View Overlay:**
   - Click "Toggle Text Overlay" to see detected text boxes on the image
   - Green boxes show where text was detected

6. **Clear ROI:**
   - Click "Clear ROI Selection" to remove the selection

## Project Structure

```
OCR/
├── ocr_scanner.py      # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## OCR Preprocessing

The application includes automatic image preprocessing to improve OCR accuracy:
- Grayscale conversion
- Otsu thresholding
- Denoising

## Troubleshooting

**Issue: "TesseractNotFoundError"**
- Solution: Make sure Tesseract OCR is installed and added to your system PATH

**Issue: Camera not working**
- Solution: Check if your camera is being used by another application, or try a different camera index

**Issue: Poor OCR results**
- Solution: Try selecting a smaller ROI, ensure good lighting, and use high-quality images with clear text

## 🎥 Video Demonstration Guide (20-40 seconds)

### Quick Steps to Record:

1. **Prepare a test image:**
   - Find or create an image with clear printed text (a book page, document, sign, etc.)
   - Save it somewhere easy to access

2. **Start screen recording:**
   - **Windows:** Press `Win + G` to open Game Bar, click record button
   - **OR use:** OBS Studio (free), Windows Screen Recorder
   - **macOS:** `Cmd + Shift + 5` for built-in screen recording
   - **Linux:** OBS Studio or SimpleScreenRecorder

3. **Run the application:**
   ```bash
   python ocr_scanner.py
   ```

4. **Record this sequence (20-40 seconds):**
   - [2 sec] Show the GUI window opening
   - [3 sec] Click "Load Image" and select your test image
   - [2 sec] Image appears in the window
   - [2 sec] Click "Run OCR" button
   - [3 sec] Show extracted text appearing in the right panel
   - [3 sec] Click "Toggle Text Overlay" to show green boxes on detected text
   - [Optional: 5 sec] Show ROI selection (click and drag on image, then run OCR again)

5. **Stop recording and save!**

### Tips for a Great Video:
- ✅ Use an image with clear, printed text (not handwritten)
- ✅ Make sure the GUI window is clearly visible
- ✅ Speak or add text overlay explaining what you're doing
- ✅ Keep it under 40 seconds
- ✅ Show the extracted text clearly visible in the GUI

## Technologies Used

- **PyQt5** - GUI framework
- **PyTesseract** - OCR engine wrapper
- **OpenCV** - Image processing and camera handling
- **Pillow (PIL)** - Image manipulation
- **NumPy** - Array operations

## License

This project is created for educational purposes as part of the "AI Without ML" course assignment.


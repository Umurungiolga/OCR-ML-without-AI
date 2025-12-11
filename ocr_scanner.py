import sys
import cv2
import numpy as np
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QTextEdit, 
                             QFileDialog, QMessageBox, QComboBox)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal
from PyQt5.QtGui import QImage, QPixmap, QFont, QPainter, QPen, QColor
import pytesseract
from PIL import Image
import os
import platform

# Auto-detect Tesseract path on Windows
if platform.system() == 'Windows':
    tesseract_paths = [
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
    ]
    for path in tesseract_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            break

class CameraThread(QThread):
    """Thread for capturing camera frames"""
    frame_ready = pyqtSignal(np.ndarray)
    
    def __init__(self):
        super().__init__()
        self.running = False
        self.cap = None
        
    def start_camera(self, camera_index=0):
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            return False
        self.running = True
        self.start()
        return True
        
    def stop_camera(self):
        self.running = False
        if self.cap:
            self.cap.release()
            
    def run(self):
        while self.running:
            ret, frame = self.cap.read()
            if ret:
                self.frame_ready.emit(frame)
            self.msleep(30)  # ~30 FPS

class OCRScannerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_image = None
        self.processed_image = None
        self.roi_selection = None
        self.roi_start = None
        self.roi_end = None
        self.selecting_roi = False
        self.camera_thread = None
        self.camera_active = False
        self._showing_overlay = False
        
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('AI Without ML - Printed Text Scanner')
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        
        # Left panel - Image display
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # Image label with ROI selection capability
        self.image_label = QLabel()
        self.image_label.setMinimumSize(800, 600)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("border: 2px solid #333; background-color: #f0f0f0;")
        self.image_label.setText("No image loaded")
        self.image_label.mousePressEvent = self.image_mouse_press
        self.image_label.mouseMoveEvent = self.image_mouse_move
        self.image_label.mouseReleaseEvent = self.image_mouse_release
        
        # Camera controls
        camera_layout = QHBoxLayout()
        self.camera_combo = QComboBox()
        self.camera_combo.addItems(["Camera 0", "Camera 1", "Camera 2"])
        self.camera_btn = QPushButton("Start Camera")
        self.camera_btn.clicked.connect(self.toggle_camera)
        self.capture_btn = QPushButton("Capture Frame")
        self.capture_btn.clicked.connect(self.capture_frame)
        self.capture_btn.setEnabled(False)
        camera_layout.addWidget(QLabel("Camera:"))
        camera_layout.addWidget(self.camera_combo)
        camera_layout.addWidget(self.camera_btn)
        camera_layout.addWidget(self.capture_btn)
        
        left_layout.addWidget(self.image_label)
        left_layout.addLayout(camera_layout)
        
        # Right panel - Controls and text display
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_panel.setMaximumWidth(400)
        
        # File operations
        file_group = QWidget()
        file_layout = QVBoxLayout(file_group)
        
        load_btn = QPushButton("Load Image")
        load_btn.clicked.connect(self.load_image)
        load_btn.setStyleSheet("padding: 10px; font-size: 14px;")
        
        file_layout.addWidget(load_btn)
        
        # OCR controls
        ocr_group = QWidget()
        ocr_layout = QVBoxLayout(ocr_group)
        
        ocr_btn = QPushButton("Run OCR")
        ocr_btn.clicked.connect(self.run_ocr)
        ocr_btn.setStyleSheet("padding: 10px; font-size: 14px; background-color: #4CAF50; color: white;")
        
        clear_roi_btn = QPushButton("Clear ROI Selection")
        clear_roi_btn.clicked.connect(self.clear_roi)
        clear_roi_btn.setStyleSheet("padding: 10px; font-size: 14px;")
        
        ocr_layout.addWidget(ocr_btn)
        ocr_layout.addWidget(clear_roi_btn)
        
        # Text display
        text_label = QLabel("Extracted Text:")
        text_label.setFont(QFont("Arial", 12, QFont.Bold))
        
        self.text_display = QTextEdit()
        self.text_display.setMinimumHeight(300)
        self.text_display.setFont(QFont("Arial", 11))
        self.text_display.setReadOnly(True)
        
        # Overlay toggle
        overlay_btn = QPushButton("Toggle Text Overlay")
        overlay_btn.clicked.connect(self.toggle_overlay)
        overlay_btn.setStyleSheet("padding: 10px; font-size: 14px; background-color: #2196F3; color: white;")
        
        right_layout.addWidget(file_group)
        right_layout.addWidget(ocr_group)
        right_layout.addWidget(text_label)
        right_layout.addWidget(self.text_display)
        right_layout.addWidget(overlay_btn)
        right_layout.addStretch()
        
        # Add panels to main layout
        main_layout.addWidget(left_panel, 2)
        main_layout.addWidget(right_panel, 1)
        
        # Status bar
        self.statusBar().showMessage("Ready - Load an image or start camera to begin")
        
    def load_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Image", "", 
            "Image Files (*.png *.jpg *.jpeg *.bmp *.tiff *.gif)"
        )
        if file_path:
            self.load_image_from_path(file_path)
            
    def load_image_from_path(self, file_path):
        try:
            image = cv2.imread(file_path)
            if image is None:
                QMessageBox.warning(self, "Error", "Could not load image file.")
                return
            self.current_image = image.copy()
            self.processed_image = None
            self.clear_roi()
            self.display_image(self.current_image)
            self.statusBar().showMessage(f"Image loaded: {os.path.basename(file_path)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error loading image: {str(e)}")
            
    def toggle_camera(self):
        if not self.camera_active:
            camera_index = self.camera_combo.currentIndex()
            if self.camera_thread is None:
                self.camera_thread = CameraThread()
                self.camera_thread.frame_ready.connect(self.display_camera_frame)
            
            if self.camera_thread.start_camera(camera_index):
                self.camera_active = True
                self.camera_btn.setText("Stop Camera")
                self.capture_btn.setEnabled(True)
                self.statusBar().showMessage("Camera active - Click 'Capture Frame' to capture")
            else:
                QMessageBox.warning(self, "Error", "Could not open camera.")
        else:
            self.stop_camera()
            
    def stop_camera(self):
        if self.camera_thread:
            self.camera_thread.stop_camera()
            self.camera_thread.wait()
        self.camera_active = False
        self.camera_btn.setText("Start Camera")
        self.capture_btn.setEnabled(False)
        self.statusBar().showMessage("Camera stopped")
        
    def display_camera_frame(self, frame):
        self.current_image = frame.copy()
        self.display_image(frame)
        
    def capture_frame(self):
        if self.current_image is not None:
            self.stop_camera()
            self.processed_image = None
            self.clear_roi()
            self.statusBar().showMessage("Frame captured - You can now run OCR")
            
    def image_mouse_press(self, event):
        if self.current_image is None:
            return
        if event.button() == Qt.LeftButton:
            self.selecting_roi = True
            # Convert widget coordinates to image coordinates
            pixmap = self.image_label.pixmap()
            if pixmap:
                label_size = self.image_label.size()
                pixmap_size = pixmap.size()
                
                scale_x = pixmap_size.width() / self.current_image.shape[1]
                scale_y = pixmap_size.height() / self.current_image.shape[0]
                
                x = int((event.x() - (label_size.width() - pixmap_size.width()) / 2) / scale_x)
                y = int((event.y() - (label_size.height() - pixmap_size.height()) / 2) / scale_y)
                
                x = max(0, min(x, self.current_image.shape[1] - 1))
                y = max(0, min(y, self.current_image.shape[0] - 1))
                
                self.roi_start = (x, y)
                self.roi_end = (x, y)
                
    def image_mouse_move(self, event):
        if self.selecting_roi and self.current_image is not None:
            pixmap = self.image_label.pixmap()
            if pixmap:
                label_size = self.image_label.size()
                pixmap_size = pixmap.size()
                
                scale_x = pixmap_size.width() / self.current_image.shape[1]
                scale_y = pixmap_size.height() / self.current_image.shape[0]
                
                x = int((event.x() - (label_size.width() - pixmap_size.width()) / 2) / scale_x)
                y = int((event.y() - (label_size.height() - pixmap_size.height()) / 2) / scale_y)
                
                x = max(0, min(x, self.current_image.shape[1] - 1))
                y = max(0, min(y, self.current_image.shape[0] - 1))
                
                self.roi_end = (x, y)
                self.display_image(self.current_image, show_roi=True)
                
    def image_mouse_release(self, event):
        if event.button() == Qt.LeftButton:
            self.selecting_roi = False
            if self.roi_start and self.roi_end:
                # Ensure ROI is valid
                x1, y1 = self.roi_start
                x2, y2 = self.roi_end
                x1, x2 = min(x1, x2), max(x1, x2)
                y1, y2 = min(y1, y2), max(y1, y2)
                
                if abs(x2 - x1) > 10 and abs(y2 - y1) > 10:  # Minimum ROI size
                    self.roi_selection = (x1, y1, x2, y2)
                    self.statusBar().showMessage(f"ROI selected: ({x1}, {y1}) to ({x2}, {y2})")
                else:
                    self.roi_selection = None
                    
    def clear_roi(self):
        self.roi_selection = None
        self.roi_start = None
        self.roi_end = None
        if self.current_image is not None:
            self.display_image(self.current_image)
            
    def preprocess_image(self, image):
        """Preprocess image for better OCR results"""
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image.copy()
            
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(thresh, None, 10, 7, 21)
        
        return denoised
        
    def run_ocr(self):
        if self.current_image is None:
            QMessageBox.warning(self, "Warning", "Please load an image or capture from camera first.")
            return
            
        try:
            # Get ROI if selected, otherwise use full image
            if self.roi_selection:
                x1, y1, x2, y2 = self.roi_selection
                roi_image = self.current_image[y1:y2, x1:x2]
            else:
                roi_image = self.current_image.copy()
                
            # Preprocess image
            processed = self.preprocess_image(roi_image)
            
            # Run OCR
            self.statusBar().showMessage("Running OCR...")
            QApplication.processEvents()
            
            # Use PyTesseract
            custom_config = r'--oem 3 --psm 6'
            text = pytesseract.image_to_string(processed, config=custom_config)
            
            # Get detailed data for overlay
            data = pytesseract.image_to_data(processed, output_type=pytesseract.Output.DICT, config=custom_config)
            
            # Display text
            self.text_display.setText(text if text.strip() else "No text detected")
            
            # Create overlay image
            self.create_overlay(roi_image, data)
            
            self.statusBar().showMessage("OCR completed successfully")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"OCR Error: {str(e)}\n\nMake sure Tesseract OCR is installed.")
            self.statusBar().showMessage("OCR failed")
            
    def create_overlay(self, image, ocr_data):
        """Create image with text overlay"""
        overlay_image = image.copy()
        
        n_boxes = len(ocr_data['text'])
        for i in range(n_boxes):
            if int(ocr_data['conf'][i]) > 30:  # Confidence threshold
                text = ocr_data['text'][i].strip()
                if text:
                    x, y, w, h = ocr_data['left'][i], ocr_data['top'][i], ocr_data['width'][i], ocr_data['height'][i]
                    # Draw rectangle
                    cv2.rectangle(overlay_image, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    # Draw text
                    cv2.putText(overlay_image, text, (x, y - 10), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        self.processed_image = overlay_image
        self.display_image(self.current_image, show_overlay=True)
        
    def toggle_overlay(self):
        if self.processed_image is not None:
            self._showing_overlay = not self._showing_overlay
            self.display_image(self.current_image, show_overlay=self._showing_overlay)
        else:
            QMessageBox.information(self, "Info", "Run OCR first to generate overlay preview.")
            
    def display_image(self, image, show_roi=False, show_overlay=False):
        """Display image in the label with optional ROI and overlay"""
        display_image = image.copy()
        
        # Apply ROI selection rectangle
        if show_roi and self.roi_start and self.roi_end:
            x1, y1 = self.roi_start
            x2, y2 = self.roi_end
            cv2.rectangle(display_image, (x1, y1), (x2, y2), (255, 0, 0), 2)
        elif self.roi_selection:
            x1, y1, x2, y2 = self.roi_selection
            cv2.rectangle(display_image, (x1, y1), (x2, y2), (0, 0, 255), 2)
            
        # Apply overlay if requested
        if show_overlay and self.processed_image is not None:
            if self.roi_selection:
                x1, y1, x2, y2 = self.roi_selection
                overlay_resized = cv2.resize(self.processed_image, (x2 - x1, y2 - y1))
                display_image[y1:y2, x1:x2] = overlay_resized
            else:
                display_image = self.processed_image.copy()
                if self.roi_selection:
                    x1, y1, x2, y2 = self.roi_selection
                    cv2.rectangle(display_image, (x1, y1), (x2, y2), (0, 0, 255), 2)
        
        # Convert to QPixmap
        height, width, channel = display_image.shape
        bytes_per_line = 3 * width
        q_image = QImage(display_image.data, width, height, bytes_per_line, QImage.Format_RGB888).rgbSwapped()
        pixmap = QPixmap.fromImage(q_image)
        
        # Scale to fit label while maintaining aspect ratio
        label_size = self.image_label.size()
        scaled_pixmap = pixmap.scaled(label_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        
        self.image_label.setPixmap(scaled_pixmap)
        
    def closeEvent(self, event):
        """Clean up on close"""
        self.stop_camera()
        event.accept()

def main():
    app = QApplication(sys.argv)
    window = OCRScannerApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()


import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QGroupBox, QFrame, QGridLayout, QPushButton, QFileDialog
)
from PyQt5.QtCore import Qt, QDateTime, QTimer
from PyQt5.QtGui import QPixmap, QImage, QFont
import cv2
import mediapipe as mp
import numpy as np
import pygame
import time

# Colors class remains the same
class Colors:
    PRIMARY = "#3b82f6"
    SUCCESS = "#10b981"
    DANGER = "#ef4444"
    BACKGROUND = "#f0f2f5"
    WHITE = "#ffffff"
    TEXT = "#374151"
    BORDER = "#e5e7eb"

class Styles:
    WINDOW = f"""
        QWidget {{
            background-color: {Colors.BACKGROUND};
            font-family: Arial;
        }}
    """

    FRAME = f"""
        QFrame {{
            background-color: {Colors.WHITE};
            border-radius: 10px;
            padding: 15px;
        }}
    """

    VIDEO_FRAME = f"""
        QFrame {{
            background-color: {Colors.WHITE};
            border-radius: 10px;
            padding: 15px;
        }}
        QLabel {{
            background-color: black;
            border-radius: 5px;
        }}
    """

    STATUS_NORMAL = f"""
        QFrame {{
            background-color: {Colors.SUCCESS};
            border-radius: 10px;
            padding: 15px;
            margin: 10px;
        }}
        QLabel {{
            color: {Colors.WHITE};
            font-size: 24px;
            font-weight: bold;
            qproperty-alignment: AlignCenter;
        }}
    """

    STATUS_ALERT = f"""
        QFrame {{
            background-color: {Colors.DANGER};
            border-radius: 10px;
            padding: 15px;
            margin: 10px;
        }}
        QLabel {{
            color: {Colors.WHITE};
            font-size: 24px;
            font-weight: bold;
            qproperty-alignment: AlignCenter;
        }}
    """

    GROUP = f"""
        QGroupBox {{
            background-color: {Colors.WHITE};
            border-radius: 10px;
            padding: 15px;
            margin-top: 10px;
            font-size: 14px;
        }}
        QGroupBox::title {{
            color: {Colors.TEXT};
            padding: 5px;
        }}
    """

    BUTTON = f"""
        QPushButton {{
            background-color: {Colors.PRIMARY};
            color: {Colors.WHITE};
            border-radius: 5px;
            padding: 8px 15px;
            font-size: 14px;
            font-weight: bold;
            width: 100%;
            margin-top: 10px;
        }}
        QPushButton:hover {{
            background-color: #2563eb;
        }}
    """

class DrowningDetectionSystem(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Drowning Detection System")
        self.setGeometry(100, 100, 1280, 720)
        self.setStyleSheet(Styles.WINDOW)
        self.video_source = None
        self.setupUI()
        self.initializeMediapipe()
        self.startTimers()

    def setupUI(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        # Header with current time
        self.header = QFrame()
        self.header.setStyleSheet(Styles.FRAME)
        header_layout = QHBoxLayout(self.header)

        self.time_label = QLabel()
        self.time_label.setFont(QFont('Arial', 14))
        header_layout.addWidget(self.time_label)

        main_layout.addWidget(self.header)

        # Content area
        content = QHBoxLayout()
        content.setSpacing(20)

        # Left side - Video feed and status
        self.setupVideoFeed(content)

        # Right side - Statistics and video selection
        self.setupStatistics(content)

        main_layout.addLayout(content)
        self.setLayout(main_layout)

    def setupVideoFeed(self, parent_layout):
        video_container = QFrame()
        video_container.setStyleSheet(Styles.VIDEO_FRAME)
        video_layout = QVBoxLayout(video_container)

        # Video display
        self.video_label = QLabel()
        self.video_label.setFixedSize(900, 500)
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setText("No video selected")
        video_layout.addWidget(self.video_label)

        # Status display
        self.status_frame = QFrame()
        self.status_frame.setMinimumHeight(80)
        self.status_frame.setStyleSheet(Styles.STATUS_NORMAL)
        status_layout = QVBoxLayout(self.status_frame)
        status_layout.setContentsMargins(0, 0, 0, 0)

        self.status_label = QLabel("Status: Normal")
        self.status_label.setAlignment(Qt.AlignCenter)
        status_layout.addWidget(self.status_label)

        video_layout.addWidget(self.status_frame)
        parent_layout.addWidget(video_container)

    def setupStatistics(self, parent_layout):
        right_side_layout = QVBoxLayout()

        # Statistics
        stats_group = QGroupBox("Statistics")
        stats_group.setStyleSheet(Styles.GROUP)
        stats_layout = QGridLayout()

        stats = [
            ("Today's Events:", "0"),
            ("Total Alerts:", "0"),
        ]

        for i, (label, value) in enumerate(stats):
            stats_layout.addWidget(QLabel(label), i, 0)
            value_label = QLabel(value)
            value_label.setStyleSheet(f"background: {Colors.BACKGROUND}; padding: 5px; border-radius: 5px;")
            stats_layout.addWidget(value_label, i, 1)

        stats_group.setLayout(stats_layout)
        right_side_layout.addWidget(stats_group)

        # Add select video button below statistics
        select_video_btn = QPushButton("Select Video File")
        select_video_btn.setStyleSheet(Styles.BUTTON)
        select_video_btn.clicked.connect(self.selectVideo)
        right_side_layout.addWidget(select_video_btn)

        right_side_layout.addStretch()
        parent_layout.addLayout(right_side_layout)

    def initializeMediapipe(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        self.mp_draw = mp.solutions.drawing_utils
        self.alarm_path = "assets_alarm.mp3"
        self.flag = 0
        self.frame_check = 20
        self.last_alarm_time = 0
        self.alarm_delay = 2  # Delay 2 seconds
        self.alert_timer = QTimer()  # Timer สำหรับหน่วงเวลา Alert
        self.alert_timer.timeout.connect(self.resetStatus)  # เมื่อ Timer หมดเวลาให้เรียก resetStatus
        pygame.mixer.init()

    def selectVideo(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Select Video File",
            "",
            "Video Files (*.mp4 *.avi *.mov *.mkv);;All Files (*.*)"
        )
        if file_name:
            if self.video_source is not None:
                self.video_source.release()
            self.video_source = cv2.VideoCapture(file_name)
            if not self.video_source.isOpened():
                self.video_label.setText("Error opening video file")
            else:
                # ดึงค่า FPS จากวิดีโอ
                fps = self.video_source.get(cv2.CAP_PROP_FPS)
                if fps <= 0:
                    fps = 60  # กำหนดค่าเริ่มต้นเป็น 60 FPS หากอ่านค่าไม่ได้
                self.frame_delay = int(1000 / fps)  # คำนวณเวลาเฟรมเป็นมิลลิวินาที
                self.video_timer.start(self.frame_delay)  # ตั้งค่า Timer ตามความเร็ววิดีโอ
                self.updateStatus("Normal")

    def startTimers(self):
        # Video update timer (จะเริ่มทำงานเมื่อเลือกวิดีโอ)
        self.video_timer = QTimer()
        self.video_timer.timeout.connect(self.updateVideo)

        # Clock update timer
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self.updateClock)
        self.clock_timer.start(1000)  # อัปเดตเวลาปัจจุบันทุก 1 วินาที

    def calc_angle(self, a, b, c):
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)
        radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
        angle = np.abs(radians * 180 / np.pi)
        if angle > 180.0:
            angle = 360 - angle
        return angle

    def play_alarm(self):
        current_time = time.time()
        if current_time - self.last_alarm_time > self.alarm_delay:
            pygame.mixer.music.load(self.alarm_path)
            pygame.mixer.music.play()
            self.last_alarm_time = current_time

    def updateVideo(self):
        if self.video_source is not None and self.video_source.isOpened():
            ret, frame = self.video_source.read()
            if ret:
                frame = cv2.flip(frame, 1)
                imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.pose.process(imgRGB)

                if results.pose_landmarks:
                    self.mp_draw.draw_landmarks(frame, results.pose_landmarks, self.mp_pose.POSE_CONNECTIONS)
                    landmarks = results.pose_landmarks.landmark

                    # Left arm
                    l_shoulder = [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                                  landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                    l_elbow = [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
                               landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                    l_wrist = [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x,
                               landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y]

                    # Right arm
                    r_shoulder = [landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,
                                  landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
                    r_elbow = [landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,
                               landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
                    r_wrist = [landmarks[self.mp_pose.PoseLandmark.RIGHT_WRIST.value].x,
                               landmarks[self.mp_pose.PoseLandmark.RIGHT_WRIST.value].y]

                    # Calculate angles
                    l_ang = self.calc_angle(l_shoulder, l_elbow, l_wrist)
                    r_ang = self.calc_angle(r_shoulder, r_elbow, r_wrist)

                    # Check for drowning conditions
                    if (l_wrist[1] < l_elbow[1] < l_shoulder[1] and l_ang > 150) or \
                       (r_wrist[1] < r_elbow[1] < r_shoulder[1] and r_ang > 150):
                        self.flag += 1
                        if self.flag >= self.frame_check:
                            self.updateStatus("Alert")
                            self.play_alarm()
                            self.alert_timer.start(8000)  # หน่วงเวลา 2 วินาที
                    else:
                        self.flag = 0

                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, ch = frame.shape
                img = QImage(frame.data, w, h, ch * w, QImage.Format_RGB888)
                scaled_pixmap = QPixmap.fromImage(img).scaled(
                    self.video_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation
                )
                self.video_label.setPixmap(scaled_pixmap)
            else:
                # Video ended, restart from beginning
                self.video_source.set(cv2.CAP_PROP_POS_FRAMES, 0)

    def updateClock(self):
        current_time = QDateTime.currentDateTime().toString("dddd, MMMM d, yyyy hh:mm:ss")
        self.time_label.setText(current_time)

    def resetStatus(self):
        """เปลี่ยนสถานะกลับเป็น Normal เมื่อหมดเวลา"""
        self.updateStatus("Normal")
        self.alert_timer.stop()  # หยุด Timer

    def updateStatus(self, status):
        if status == "Normal":
            self.status_frame.setStyleSheet(Styles.STATUS_NORMAL)
            self.status_label.setText("Status: Normal")
        else:
            self.status_frame.setStyleSheet(Styles.STATUS_ALERT)
            self.status_label.setText("Status: Drowning Detected!!!")

    def closeEvent(self, event):
        if self.video_source is not None:
            self.video_source.release()
        self.video_timer.stop()
        self.clock_timer.stop()
        self.alert_timer.stop()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DrowningDetectionSystem()
    window.show()
    sys.exit(app.exec_())
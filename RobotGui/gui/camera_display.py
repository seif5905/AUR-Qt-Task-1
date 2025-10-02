from PySide6.QtWidgets import QWidget,QLabel,QVBoxLayout
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import Qt
from RobotGui.core.cv import Camera

class CameraDisplay(QWidget):
    def __init__(self, parent: QWidget):
        super().__init__(parent)

        self._camera_device = Camera()

        self._layout = QVBoxLayout(self)

        self._frame_view = QLabel(self)
        #self._frame_view.setScaledContents(True)
        self._frame_view.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self._layout.addWidget(self._frame_view)

        self.update_view()

    def update_view(self):
        frame = self._camera_device.frame
        if frame is None:
            return
        image = QImage(frame.data, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_BGR888)
        self._frame_view.setPixmap(QPixmap.fromImage(image))
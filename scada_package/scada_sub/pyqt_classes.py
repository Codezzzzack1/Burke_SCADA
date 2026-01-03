from PyQt6.QtGui import QPainter, QColor, QPalette
from PyQt6.QtWidgets import QMainWindow, QPushButton, QApplication, QLabel, QCheckBox, QComboBox, QListWidget, QLCDNumber, QSlider, QRadioButton, QSpinBox, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QStackedLayout, QMessageBox
from PyQt6.QtCore import pyqtSignal, pyqtProperty, QSize, QTimer, QThread, QCoreApplication, Qt
from pylogix import PLC
import pyqtgraph as pygraph
import datetime as dTime
import pandas as pd
import time
import os
import csv


class MyDict(dict):
  # __init__ function
  def __init__(self):
    self = dict()
 
  # Function to add key:value
  def add(self, key, value):
    self[key] = value

# Function to add multiple key:value
  def multi_add(self, tuple_list: list):
    for key, value in tuple_list:
        self[key] = value

class MainWindow(QMainWindow):
    def __init__(self, **kwargs):

        super().__init__()
        self.btn = QPushButton
        self.lbl = QLabel
        self.chkbx = QCheckBox
        self.combo = QComboBox
        self.lstbx = QListWidget
        self.lcd_num = QLCDNumber
        self.slider = QSlider
        self.rad_btn = QRadioButton
        self.spin_box = QSpinBox
        self.box_layout = QVBoxLayout()
        self.horz_layout = QHBoxLayout()
        self.grid_layout = QGridLayout()
        self.stack_layout = QStackedLayout()
        self.data_collector = DataCollectorThread
        self.indicator = IOIndicator
        self.redundant_indicator = RedundantIOIndicator
        self.graph = pygraph
        self.widget = QWidget()
        self.layout = None
        self.clock = "Waiting"
        self.title = "No Title" 
        self.date_time()
        self.window_time = self.nTime
        self.window_date = self.nDate
        self.threads = []
        self.core = kwargs['parent']
        self.popups = []
        self.menu_btn = None

        
        if 'title' in kwargs:
            self.setWindowTitle(kwargs['title'])
            self.title = kwargs['title']
        else:
            self.setWindowTitle("No Title Provided")
            self.title = "No Title Provided"

        if 'menu_btn' in kwargs:
            self.menu_btn = kwargs['menu_btn']
            
        if self.menu_btn:
            self.menu_btn.setEnabled(False)

        self.timer = QTimer()
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.recurring_timer)
        self.timer.start()

        # QCoreApplication.instance().aboutToQuit.connect(self.close_event)

        self.show()

    # close and cleanup event
    def closeEvent(self, event):
        if self.menu_btn:
            self.menu_btn.setEnabled(True)
        for t in self.threads:
            t.stop()
        event.accept()

    # Define date and time for window
    def date_time(self):
        
        self.dtN = dTime.datetime.now()
        self.dNow = self.dtN.date()
        self.tNow = self.dtN.time()
        self.nDate = self.dNow.strftime('%m/%d/%Y')
        self.newDate = self.dNow.strftime('%m_%d_%Y')
        self.new_time = self.tNow.strftime('%H_%M')
        self.nTime = self.tNow.strftime('%H:%M:%S')
        self.nMonth = self.dNow.strftime('%m')
        self.nDay = self.dNow.strftime('%d')
        self.nMinute = self.tNow.strftime('%M')
        self.nSecond = self.tNow.strftime('%S')
        self.nMonthYear = self.dNow.strftime('%m_%Y')

    def recurring_timer(self):
        self.date_time()
        self.clock = f"{self.title}     {self.nDate} {self.nTime}"
        self.setWindowTitle(self.clock) 
        if self.core is not None:
            if not self.core.isVisible():
                self.close()

    def plot_line(self, grph, name, minutes, temperature, pen, brush):
        grph.plot(
            minutes,
            temperature,
            name=name,
            pen=pen,
            symbol=None,
            symbolSize=None,
            symbolBrush=brush,
        )

    def csv_reader(self, filename):
        dict_return = MyDict()
        if os.path.exists(filename):
            reader = pd.read_csv(filename, header=0) #, on_bad_lines='skip'
            return reader
            
    def csv_writer(self, filename, data:dict, header:list):
        file_exists = os.path.exists(filename)
        if not file_exists:
            with open(filename, 'w') as file:
                dict_writer = csv.DictWriter(file, fieldnames=header)
                dict_writer.writeheader()
                dict_writer.writerow(data)
        else:
            with open(filename, 'a') as file:
                dict_writer = csv.DictWriter(file, fieldnames=header)
                dict_writer.writerow(data)

class IOIndicator(QWidget):
    def __init__(self, parent=None, **kwargs):
        super().__init__(parent)
        self._status = False  # False for "off" (e.g., no IO), True for "on" (e.g., IO active)
        self.setFixedSize(QSize(200, 40)) # Set a fixed size for the indicator

        if 'ind_dict' in kwargs:
            self.indicators = kwargs['ind_dict']
            if 'text_on' in self.indicators:
                self._on_label = self.indicators['text_on']
            else:
                self._on_label = "Indicator ON"

            if 'text_off' in self.indicators:
                self._off_label = self.indicators['text_off']
            else:
                self._off_label = "Indicator OFF"

            if '_not' in self.indicators:
                self._not = self.indicators['_not']
            else:
                self._not = False

            if 'redundant' in self.indicators:
                self._redundant = self.indicators['redundant']
            else:
                self._redundant = False
                

    @pyqtProperty(bool)
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if self._status != value:
            self._status = value
            self.update()  # Trigger a repaint when the status changes

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing) # For smooth edges
        
        # Define colors based on status
        if self._not:
            if not self._status:
                color = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
        else:
            if self._status:
                color = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label

        # Set the brush (fill color) and pen (outline)
        painter.setBrush(color)
        painter.setPen(QColor(Qt.GlobalColor.black))

        # Draw an ellipse (circle) that fills the entire widget area
        rect = self.contentsRect()
        painter.drawRect(rect)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self._label)
        painter.end()

class RedundantIOIndicator(QWidget):
    def __init__(self, parent=None, **kwargs):
        super().__init__(parent)
        self._status = [False, False, False]  # False for "off" (e.g., no IO), True for "on" (e.g., IO active)
        self.setFixedSize(QSize(200, 60)) # Set a fixed size for the indicator

        if 'ind_dict' in kwargs:
            self.indicators = kwargs['ind_dict']
            if 'text_on' in self.indicators:
                self._on_label = self.indicators['text_on']
            else:
                self._on_label = "Indicator ON"

            if 'text_off' in self.indicators:
                self._off_label = self.indicators['text_off']
            else:
                self._off_label = "Indicator OFF"

            if '_not' in self.indicators:
                self._not = self.indicators['_not']
            else:
                self._not = False
            if 'redundant' in self.indicators:
                self._redundant = self.indicators['redundant']
            else:
                self._redundant = False

    @pyqtProperty(bool)
    def status(self):
        return self._status

    @status.setter
    def status(self, value:list):
        if self._status != value:
            self._status = value
            self.update()  # Trigger a repaint when the status changes

    def paintEvent(self, event):
        painter0 = QPainter(self)
        painter1 = QPainter(self)
        painter2 = QPainter(self)
        painter0.setRenderHint(QPainter.RenderHint.Antialiasing) # For smooth edges
        painter1.setRenderHint(QPainter.RenderHint.Antialiasing) # For smooth edges
        painter2.setRenderHint(QPainter.RenderHint.Antialiasing) # For smooth edges

        # Define colors based on status
        if self._not:
            if not self._status[0]:
                color0 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color0 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
            if not self._status[1]:
                color1 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color1 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
            if not self._status[2]:
                color2 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color2 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
        else:
            if self._status[0]:
                color0 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color0 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
            if self._status[1]:
                color1 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color1 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label
            if self._status[2]:
                color2 = QColor(Qt.GlobalColor.green) # Active status color
                self._label = self._on_label
            else:
                color2 = QColor(Qt.GlobalColor.red) # Inactive status color
                self._label = self._off_label

        # Set the brush (fill color) and pen (outline)
        painter0.setBrush(color0)
        painter1.setBrush(color1)
        painter2.setBrush(color2)
        painter0.setPen(QColor(Qt.GlobalColor.black))
        painter1.setPen(QColor(Qt.GlobalColor.black))
        painter2.setPen(QColor(Qt.GlobalColor.black))

        # Draw an ellipse (circle) that fills the entire widget area
        rect0 = self.contentsRect()
        rect1 = self.contentsRect()
        rect2 = self.contentsRect()
        rect0.setWidth(rect0.width() // 2)
        rect1.setWidth(rect1.width() // 2)
        rect1.setHeight(rect0.height() // 2)
        rect2.setWidth(rect2.width() // 2)
        rect2.setHeight(rect0.height() // 2)
        rect1.moveLeft(rect0.width())
        rect1.moveTop(0)
        rect2.moveLeft(rect0.width())
        rect2.moveBottom(rect0.height())    
        painter2.drawRect(rect2)
        painter1.drawRect(rect1)
        painter0.drawRect(rect0)
        painter0.drawText(rect0, Qt.AlignmentFlag.AlignCenter, self._label)
        painter1.drawText(rect1, Qt.AlignmentFlag.AlignCenter, 'Channel A')
        painter2.drawText(rect2, Qt.AlignmentFlag.AlignCenter, 'Channel B')
        painter0.end()
        painter1.end()
        painter2.end()

class DataCollectorThread(QThread):
    data_collected = pyqtSignal(dict)
    result = MyDict()
    step = float()
    count = 0
    instance = ''

    def __init__(self, **kwargs):
        super().__init__()
        if 'seconds' in kwargs: 
            self.seconds = kwargs['seconds']
        else:
            self.seconds = 5

        if 'ip_address' and 'tags' in kwargs:
            self.ip_address = kwargs['ip_address']
            self.tags = kwargs['tags']
        else:
            QMessageBox.warning(self, 'ERROR', 'Need to add IP and tag Dictionary')
            self.tags = None
            self.ip_address = None
        self._is_running = True
        if 'instance' in kwargs:
            self.instance = kwargs['instance']
        if 'popup' in kwargs:
            self.popup = kwargs['popup']  

        
        
    def run(self):
        try:
            with PLC() as comm:
                comm.IPAddress = self.ip_address
                while self._is_running:

                    if isinstance(self.tags, dict):
                        for key in self.tags.keys():
                            tag = self.tags[key]
                            value = comm.Read(tag)
                            self.result.add(key, value.Value)
                    elif isinstance(self.tags, list):
                        for tag in self.tags:
                            value = comm.Read(tag)
                            self.result.add(tag, value.Value)

                    self.data_collected.emit(self.result)
                    self.count += 1
                    if self.count % 10 == 0:
                        print(f"{self.instance} THREAD count = {self.count}")
                    if not self.popup.isVisible():
                        self.stop()

                    time.sleep(self.seconds)  # Polling interval
        except Exception as e:
            print(e)


    def stop(self):
        self._is_running = False

class Color(QWidget):
    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)

class ThreadPool:
    def __init__(self, list_of_threads:list=[]):
        self.threads = list_of_threads

    def add_thread(self, thread):
        self.threads.append(thread)

    def stop_all(self):
        for thread in self.threads:
            thread.stop()
        self.threads.clear()

    def total_thread_count(self):
        return len(self.threads)
    
    def max_threads_reached(self, max_threads:int):
        if len(self.threads) >= max_threads:
            return True
        else:
            return False




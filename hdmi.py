import sys ## 도구 가져오기  
import random
from PyQt5.QtWidgets import *## 윈도우 창을 만들고 버튼 배치하는 도구 
from PyQt5.QtCore import *  ## plc 데이터를 실시간 그래프로 그려주는 아주 빠른 도구 입니다. 
import pyqtgraph as pg  # 트렌드 차트용
from pymodbus.client import ModbusTcpClient # PLC 통신용 미쯔비시와 라즈베리파이 데이터 주고 받는 통신규격 

class PLC_HMI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DCS HMI System 한글로 바꿔도 됌- Trend & Control")   ## 창 제목  
        self.setGeometry(100, 100, 1000, 1000)   ## 창 위치와 크기  

        # 1. 메인 레이아웃 설정
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        # 2. 상단 제어부 (수동/자동/JOG)
        self.control_group = QGroupBox("운전 제어")
        self.control_layout = QHBoxLayout()
        
        self.btn_auto = QPushButton("자동 운전")
        self.btn_manual = QPushButton("수동 운전")
        self.btn_stop = QPushButton("정지")
        self.btn_stop.setStyleSheet("background-color: red; color: white;")

        self.control_layout.addWidget(self.btn_auto)
        self.control_layout.addWidget(self.btn_manual)
        self.control_layout.addWidget(self.btn_stop)
        self.control_group.setLayout(self.control_layout)
        self.layout.addWidget(self.control_group)

        # 3. 트렌드 차트 설정 (실시간 데이터 시각화)
        self.plot_widget = pg.PlotWidget(title="실시간 데이터 트렌드 (%MW100)")
        self.plot_widget.setBackground('k') # 검정 배경
        self.plot_widget.showGrid(x=True, y=True)
        self.layout.addWidget(self.plot_widget)

        self.data_x = list(range(100))
        self.data_y = [0] * 100
        self.curve = self.plot_widget.plot(self.data_x, self.data_y, pen=pg.mkPen('g', width=2))

        # 4. 타이머 설정 (데이터 업데이트)
        self.timer = QTimer()
        self.timer.setInterval(500) # 0.5초마다 갱신
        self.timer.timeout.connect(self.update_data)
        self.timer.start()

    def update_data(self):
        # PLC에서 데이터를 읽어오는 로직 (임시로 랜덤값 생성)
        # 실제 연결 시: val = client.read_holding_registers(100, 1).registers[0]
        new_val = random.randint(0, 100) 
        
        self.data_y.pop(0)
        self.data_y.append(new_val)
        self.curve.setData(self.data_x, self.data_y)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PLC_HMI()
    window.show()
    sys.exit(app.exec_())
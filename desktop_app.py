import sys
import requests
import webbrowser
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class ChemicalApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Chemical Equipment Visualizer (Desktop)')
        self.setGeometry(100, 100, 800, 600) 

        layout = QVBoxLayout()
        
        # Text Label
        self.label = QLabel('Upload a CSV to analyze equipment data', self)
        layout.addWidget(self.label)

        # Upload Button
        self.btn = QPushButton('Upload CSV', self)
        self.btn.clicked.connect(self.openFileNameDialog)
        layout.addWidget(self.btn)

        # 1. matplotlib Figure and Canvas (The Chart area)
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.setLayout(layout)

        self.pdf_btn = QPushButton('Download PDF Report', self)
        self.pdf_btn.clicked.connect(lambda: webbrowser.open('http://localhost:8000/api/export-pdf/'))
        layout.addWidget(self.pdf_btn)

    def openFileNameDialog(self):
        options = QFileDialog.Options()
        fileName, _ = QFileDialog.getOpenFileName(self, "Select CSV", "", "CSV Files (*.csv)", options=options)
        if fileName:
            self.uploadFile(fileName)

    def uploadFile(self, filePath):
            url = 'http://localhost:8000/api/process-csv/'
            
            username = 'admin' 
            password = 'fossee2026' 
            
            try:
                with open(filePath, 'rb') as f:
                    files = {'file': f}
                    response = requests.post(url, files=files, auth=(username, password))
                    
                    if response.status_code == 200:
                        data = response.json()
                        self.label.setText(f"Success! Found {data['summary']['total_count']} items.")
                        self.update_chart(data['summary'])
                    else:
                        self.label.setText(f"Error {response.status_code}: {response.text}")
            except Exception as e:
                self.label.setText(f"Connection failed: {e}")
            url = 'http://localhost:8000/api/process-csv/'
            
            username = 'admin' 
            password = 'fossee2026'
            
            try:
                with open(filePath, 'rb') as f:
                    files = {'file': f}
                    
                    response = requests.post(url, files=files, auth=(username, password))
                    
                    if response.status_code == 200:
                        data = response.json()
                        count = data['summary']['total_count']
                        self.label.setText(f'Success! Total Items: {count}')
                        self.update_chart(data['summary']) 
                    else:
                        self.label.setText(f'Error: {response.status_code} - {response.text}')
            except Exception as e:
                self.label.setText(f'Connection Error: {e}')

    def update_chart(self, summary_data):
        # 3. Clear the old chart and draw a new one
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        # Pulling the distribution data from the Django response
        labels = list(summary_data['type_distribution'].keys())
        values = list(summary_data['type_distribution'].values())
        
        ax.bar(labels, values, color='skyblue')
        ax.set_title('Equipment Type Distribution')
        ax.set_ylabel('Count')
        ax.set_xlabel('Equipment Type')
        
        # Refresh the canvas to show the new graph
        self.canvas.draw()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = ChemicalApp()
    ex.show()
    sys.exit(app.exec_())
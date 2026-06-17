import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.playfair import Ui_MainWindow
import requests

class PlayfairApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Connect buttons to their functions
        self.ui.pushButton.clicked.connect(self.call_api_encrypt)
        self.ui.pushButton_2.clicked.connect(self.call_api_decrypt)
        self.ui.pushButton_3.clicked.connect(self.call_api_create_matrix)

    def call_api_create_matrix(self):
        url = "http://127.0.0.1:5000/api/playfair/creatematrix"
        key = self.ui.textEdit_3.toPlainText().strip()
        if not key:
            QMessageBox.warning(self, "Warning", "Please enter a key first!")
            return
            
        payload = {"key": key}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                matrix = data.get("playfair_matrix", [])
                
                # Format 5x5 matrix as text
                matrix_text = "\n".join(["  ".join(row) for row in matrix])
                self.ui.textEdit_4.setText(matrix_text)
                
                QMessageBox.information(self, "Success", "Matrix created successfully!")
            else:
                QMessageBox.critical(self, "Error", f"API Error. Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Connection Error", f"Cannot connect to API: {e}")

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/encrypt"
        plain_text = self.ui.textEdit.toPlainText().strip()
        key = self.ui.textEdit_3.toPlainText().strip()
        
        if not plain_text or not key:
            QMessageBox.warning(self, "Warning", "Please enter Plain Text and Key!")
            return
            
        payload = {
            "plain_text": plain_text,
            "key": key
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.textEdit_2.setText(data.get("encrypted_text", ""))
                
                # Also auto-update matrix if not shown yet
                self.call_api_create_matrix()
                
                QMessageBox.information(self, "Success", "Encrypted Successfully")
            else:
                QMessageBox.critical(self, "Error", f"API Error. Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Connection Error", f"Cannot connect to API: {e}")

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/decrypt"
        cipher_text = self.ui.textEdit_2.toPlainText().strip()
        key = self.ui.textEdit_3.toPlainText().strip()
        
        if not cipher_text or not key:
            QMessageBox.warning(self, "Warning", "Please enter CipherText and Key!")
            return
            
        payload = {
            "cipher_text": cipher_text,
            "key": key
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.textEdit.setText(data.get("decrypted_text", ""))
                
                # Also auto-update matrix if not shown yet
                self.call_api_create_matrix()
                
                QMessageBox.information(self, "Success", "Decrypted Successfully")
            else:
                QMessageBox.critical(self, "Error", f"API Error. Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Connection Error", f"Cannot connect to API: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayfairApp()
    window.show()
    sys.exit(app.exec_())

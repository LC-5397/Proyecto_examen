from PyQt5 import QtWidgets
import sys
from load.load_ui_productos import Load_ui_productos
from load.load_ui_empleados import Load_ui_empleados
from load.load_ui_login import Load_ui_login

def main():
    appe = QtWidgets.QApplication(sys.argv)
    window = Load_ui_login()
    window.show()
    sys.exit(appe.exec_())


if __name__ == "__main__":
    main()
import tkinter as tk
from client.gui_app import Frame, barra_menu

def main():
    root = tk.Tk()
    root.title("Cátalogo de peliculas")
    root.iconbitmap('img/cp-logo.ico')
    #Aceptar o negar el que se pueda modificar el tamaño
    root.resizable(0,0)
    barra_menu(root)
    app = Frame(root = root)

    app.mainloop()

if __name__ == '__main__':
    main()
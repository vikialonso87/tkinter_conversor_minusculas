
# IMPORTS---

import tkinter as tk

# VENTANA PRINCIPAL--

ventana = tk.Tk()
ventana.title("Mi ventana")

# FUNCTIONS---

def texto_minusculas():
    texto_usuario = entrada.get
    resultado = texto_usuario.lower()
    etiqueta_resultado = tk.Label(text=resultado)
    etiqueta_resultado.pack

# WIDGETS----

etiqueta = tk.Label(ventana, text="Introduce un texto")
etiqueta.pack()
entrada = tk.Entry(ventana)
entrada.pack()
boton = tk.Button(ventana, text="Convertir, command=texto_minusculas")
boton.pack()



# MAINLOOP---

ventana.mainloop()
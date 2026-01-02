from flask import Flask, render_template  # import Flask, Importa la clase principal de Flask para crear la aplicación web.
                                          # render Template, Importa la función que permite mostrar archivos HTML con datos dinámicos.

from productos import obtener_productos   # from Productos, Busca un archivo llamado productos.py en la misma carpeta.
                                          # import obtener_productos, Trae específicamente la función obtener_productos() de ese archivo.

app = Flask(__name__)                     # Crea el "motor" de tu sitio web.


@app.route('/')                           # "Cuando entren a la página de inicio, haz lo que diga esta función"
def mostrar_carta():                      #  Decorador y función para la ruta principal

    productos = obtener_productos()       # Llama a la funcion de obtener productos


    productos_por_categoria = {}          # Va a contener los productos organizados por categoría

    for producto in productos:            # Comienza el bucle que recorre cada producto en la lista de productos
        categoria = producto['categoria']  # aqccede a la categoria del diccionario del producto
        if categoria not in productos_por_categoria:
            productos_por_categoria[categoria] = []  # Crear lista nueva para la categoría si es que no existe una previamente
        productos_por_categoria[categoria].append(producto)  # .append(producto) Añade el producto actual a su categoria correspondiente


    return render_template('index.html',
                           productos_por_categoria=productos_por_categoria,
                           productos_todos=productos)  # Renderizar la plantilla HTML con los productos


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) # Inicia el servidor web en modo depuración
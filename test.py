from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def ip():
    # Obtiene la IP remota del cliente
    client_ip = request.remote_addr
    
    # HTML con estilos incorporados para una interfaz más amigable
    html_content = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Tu Dirección IP</title>
        <!-- Enlace a Font Awesome para iconos -->
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
        <style>
            body {{
                font-family: 'Inter', sans-serif; /* Fuente Inter, con fallback a sans-serif */
                background-color: #3E69F7; /* Color de fondo oscuro */
                color: #FFFFFF; /* Color de texto claro */
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                text-align: center;
            }}
            .container {{
                background-color: #1a1a1a; /* Contenedor con fondo más oscuro */
                padding: 40px 60px;
                border-radius: 15px;
                box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 20px;
            }}
            h1 {{
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            p {{
                font-size: 1.5em;
                font-weight: bold;
            }}
            .icon {{
                font-size: 3em;
                color: #a0f0ed; /* Color del icono */
                margin-bottom: 20px;
            }}
            /* Estilos responsivos para pantallas más pequeñas */
            @media (max-width: 600px) {{
                .container {{
                    padding: 30px 40px;
                    margin: 20px;
                }}
                h1 {{
                    font-size: 2em;
                }}
                p {{
                    font-size: 1.2em;
                }}
                .icon {{
                    font-size: 2.5em;
                }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <i class="fas fa-globe icon"></i> <!-- Icono de un globo terráqueo -->
            <h1>¡Bienvenido!</h1>
            <p>Tu IP remota es:</p>
            <p>{client_ip}</p>
        </div>
    </body>
    </html>
    """
    return html_content

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
def iniciar_sesion(usuario, password):
    usuario_correcto = "admin"
    password_correcta = "1234"

    if usuario == "" or password == "":
        return "Campos vacios"

    if usuario == usuario_correcto and password == password_correcta:
        return "Login exitoso"

    return "Usuario o contraseña incorrectos"


if __name__ == "__main__":
    resultado = iniciar_sesion("admin", "1234")
    print(resultado)
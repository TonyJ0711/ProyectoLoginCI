from app.login import iniciar_sesion


def test_login_correcto():
    assert iniciar_sesion("admin", "1234") == "Login exitoso"


def test_usuario_incorrecto():
    assert iniciar_sesion("pedro", "1234") == "Usuario o contraseña incorrectos"


def test_password_incorrecta():
    assert iniciar_sesion("admin", "0000") == "Usuario o contraseña incorrectos"


def test_campos_vacios():
    assert iniciar_sesion("", "") == "Campos vacios"
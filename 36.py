class ErrorValidacion_DAAC(Exception):
    pass

class EmailInvalidoError_DAAC(ErrorValidacion_DAAC):
    def __init__(self, email_DAAC):
        self.email_DAAC = email_DAAC
        super().__init__(f"El email '{email_DAAC}' no es válido.")

class ContrasenaDebilError_DAAC(ErrorValidacion_DAAC):
    def __init__(self, razon_DAAC):
        self.razon_DAAC = razon_DAAC
        super().__init__(f"Contraseña débil: {razon_DAAC}.")

class Usuario_DAAC:
    def __init__(self, nombre_usuario_DAAC, email_DAAC, contrasena_DAAC):
        self.nombre_usuario_DAAC = nombre_usuario_DAAC
        self._validar_email_DAAC(email_DAAC)
        self._validar_contrasena_DAAC(contrasena_DAAC)
        self.email_DAAC = email_DAAC
        self.contrasena_hash_DAAC = self._hashear_contrasena_DAAC(contrasena_DAAC)
    def _validar_email_DAAC(self, email_DAAC):
        if "@" not in email_DAAC or "." not in email_DAAC:
            raise EmailInvalidoError_DAAC(email_DAAC)
    def _validar_contrasena_DAAC(self, contrasena_DAAC):
        if len(contrasena_DAAC) < 8:
            raise ContrasenaDebilError_DAAC("demasiado corta (mínimo 8 caracteres)")
        if not any(char.isdigit() for char in contrasena_DAAC):
            raise ContrasenaDebilError_DAAC("debe contener al menos un número")
        if not any(char.isupper() for char in contrasena_DAAC):
            raise ContrasenaDebilError_DAAC("debe contener al menos una letra mayúscula")
    def _hashear_contrasena_DAAC(self, contrasena_DAAC):
        return f"HASH_{contrasena_DAAC}"
    def __str__(self):
        return f"Usuario: {self.nombre_usuario_DAAC}, Email: {self.email_DAAC}"

print("--- Demostrando Excepciones Personalizadas (DAAC) ---")

usuarios_a_crear_DAAC = [
    ("alice", "alice@ejemplo.com", "ContrasenaSegura123"),
    ("bob", "bob_ejemplo.com", "pass1"),
    ("charlie", "charlie@dominio.com", "corta"),
    ("david", "david@web.org", "sinmayusculas123"),
    ("eve", "eve@otra.net", "SinNumeros"),
]

for nombre_DAAC, email_DAAC, contrasena_DAAC in usuarios_a_crear_DAAC:
    try:
        print(f"\nIntentando crear usuario: {nombre_DAAC}")
        nuevo_usuario_DAAC = Usuario_DAAC(nombre_DAAC, email_DAAC, contrasena_DAAC)
        print(f"Éxito: {nuevo_usuario_DAAC}")
    except EmailInvalidoError_DAAC as e:
        print(f"Error de validación de email para {nombre_DAAC}: {e}")
    except ContrasenaDebilError_DAAC as e:
        print(f"Error de validación de contraseña para {nombre_DAAC}: {e}")
    except ErrorValidacion_DAAC as e:
        print(f"Error general de validación para {nombre_DAAC}: {e}")
    except Exception as e:
        print(f"Error inesperado al crear usuario {nombre_DAAC}: {e}")

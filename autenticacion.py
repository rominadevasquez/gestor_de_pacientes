# autenticacion.py
# en este modulo realizamos el Registro y autenticación de usuarios usando hashlib.scrypt (hash mas sal)

import os # para generar valores aleatorios
import hashlib #funciones criptograficas
import binascii # convertir bytes a hexadecimal
from base_de_datos import obtener_conexion  #conexion a la BD

# Parámetros scrypt
SCRYPT_N = 16384
SCRYPT_R = 8
SCRYPT_P = 1
DKLEN = 64

#Generamos un hash seguro de la contraseña usando scrypt y una sal.
#Retorna el hash en formato hexadecimal (string).

def _hash_contraseña(contraseña: str, sal: bytes) -> str:
    
    

    dk = hashlib.scrypt(
        contraseña.encode('utf-8'),
        salt=sal,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=DKLEN
    )
    return binascii.hexlify(dk).decode()


#Registra un nuevo usuario en la base de datos
#La contraseña NO se guarda en texto plano, sino qu es hasheada con sal
#Retorna True si el registro fue exitoso, False si falla

def registrar_usuario(nombre_usuario: str, contraseña: str) -> bool:
    
#Registra un nuevo usuario con contraseña hasheada. Retorna True si OK.
    
    if not nombre_usuario or not contraseña:
        return False

    sal = os.urandom(16) #genera un sal aleatorio de 16 bytes
    hash_contraseña = _hash_contraseña(contraseña, sal) #obtiene el hash de la contraseña usando la sal
    sal_hex = binascii.hexlify(sal).decode() #sal se guarda en hexadecimal para poder almacenarla como texto

    conn = obtener_conexion() #Se conecta a la a la base de datos
    try:
        conn.execute( #inserta nuevo usuario en la BD
            "INSERT INTO usuarios (nombre_usuario, hash_contraseña, sal) VALUES (?, ?, ?)",
            (nombre_usuario, hash_contraseña, sal_hex)
        )
        conn.commit() #confirmamos los cambios
        return True
    except Exception:
        #Si ocurre un error (por ejemplo usuario duplicado), retorna False
        return False
    finally:
        conn.close()

def autenticar_usuario(nombre_usuario: str, contraseña: str):
    # Verificamos las credenciales del usuario
    # se compara el hash de la contraseña ingresada con el hash almacenado
    #Retorna un diccionario con los datos del usuario si es correcto,o None si la autenticación falla
    conn = obtener_conexion() #conectamos al cursor
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE nombre_usuario = ?", (nombre_usuario,))
    fila = cur.fetchone()
    conn.close()


    if not fila:
        return None

    sal = binascii.unhexlify(fila["sal"])

    
    if _hash_contraseña(contraseña, sal) == fila["hash_contraseña"]:
        return {"id": fila["id"], "nombre_usuario": fila["nombre_usuario"]}
    return None

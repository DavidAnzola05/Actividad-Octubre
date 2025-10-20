import redis
import time

try:
    r_DAAC = redis.Redis(host='localhost', port=6379, db=0)
    r_DAAC.ping()
    print("Conectado a Redis DAAC.")
except redis.exceptions.ConnectionError as e:
    print(f"No se pudo conectar a Redis DAAC: {e}")
    print("Por favor, asegúrate de que el servidor Redis esté en ejecución.")
    exit()

print("\n--- Caché con Redis DAAC ---")
cache_key_DAAC = "datos_producto_123_DAAC"
data_to_cache_DAAC = "{'nombre': 'Teclado Mecánico DAAC', 'precio': 85}"
expiration_time_seconds_DAAC = 10
r_DAAC.setex(cache_key_DAAC, expiration_time_seconds_DAAC, data_to_cache_DAAC)
print(f"Datos '{data_to_cache_DAAC}' almacenados en caché bajo '{cache_key_DAAC}' con {expiration_time_seconds_DAAC}s de expiración.")

cached_data_DAAC = r_DAAC.get(cache_key_DAAC)
if cached_data_DAAC:
    print(f"Datos recuperados de caché: {cached_data_DAAC.decode('utf-8')}")
else:
    print("Datos no encontrados en caché (o ya expirados).")

print(f"Esperando {expiration_time_seconds_DAAC} segundos para la expiración...")
time.sleep(expiration_time_seconds_DAAC + 1)
cached_data_after_expiration_DAAC = r_DAAC.get(cache_key_DAAC)
if cached_data_after_expiration_DAAC:
    print(f"Datos recuperados de caché después de expiración: {cached_data_after_expiration_DAAC.decode('utf-8')}")
else:
    print("Datos no encontrados en caché después de expiración (como se esperaba).")

print("\n--- Sesiones con Redis DAAC ---")
session_id_DAAC = "user_session_abcde_DAAC"
user_data_DAAC = {'username_DAAC': 'coder_master_DAAC', 'last_login_DAAC': '2023-10-26 10:00:00'}
r_DAAC.hset(session_id_DAAC, mapping=user_data_DAAC)
r_DAAC.expire(session_id_DAAC, 300)
print(f"Datos de sesión para '{session_id_DAAC}' almacenados: {user_data_DAAC}")

retrieved_session_data_DAAC = r_DAAC.hgetall(session_id_DAAC)
if retrieved_session_data_DAAC:
    decoded_session_data_DAAC = {k.decode('utf-8'): v.decode('utf-8') for k, v in retrieved_session_data_DAAC.items()}
    print(f"Datos de sesión recuperados: {decoded_session_data_DAAC}")

r_DAAC.hset(session_id_DAAC, 'last_login_DAAC', '2023-10-26 10:30:00')
print(f"Campo 'last_login_DAAC' actualizado en la sesión '{session_id_DAAC}'.")

retrieved_session_data_updated_DAAC = r_DAAC.hgetall(session_id_DAAC)
decoded_session_data_updated_DAAC = {k.decode('utf-8'): v.decode('utf-8') for k, v in retrieved_session_data_updated_DAAC.items()}
print(f"Datos de sesión actualizados: {decoded_session_data_updated_DAAC}")

r_DAAC.delete(session_id_DAAC)
print(f"Sesión '{session_id_DAAC}' eliminada.")

retrieved_session_data_deleted_DAAC = r_DAAC.hgetall(session_id_DAAC)
if not retrieved_session_data_deleted_DAAC:
    print(f"Verificado: la sesión '{session_id_DAAC}' ya no existe.")

import psycopg2
import psycopg2.extras
from main.config import db_conn

def find_clientes() -> tuple | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """SELECT * FROM clientes"""
                    cursor.execute(QUERY)
                    response = cursor.fetchall()
                    for cliente in response:
                        print(cliente[1])
                    return response
        except Exception as error:
            print(f"Ocurrió un error(find_clientes()): {error}")
            return None
        finally:
            conn.close()

def agregar_cliente(nombre, apellido, email, fecha_registro, id_rol, telefono=None):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                cliente = (
                    nombre,
                    apellido,
                    email,
                    fecha_registro,
                    telefono,
                    id_rol
                )
                QUERY = f"""INSERT INTO clientes (nombre, apellido, email, fecha_registro, telefono, id_rol) 
                    VALUES {cliente} RETURNING id;"""
                cursor.execute(QUERY)
                conn.commit()
                response = cursor.fetchone()
                print(response)
                return response
    except Exception as error:
        print(f"Ocurrió un error(agregar_cliente()): { error }")
        return None
    finally:
        conn.close()

def obtner_cliente(id):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = f"SELECT * FROM clientes WHERE id = {id}"
                cursor.execute(QUERY)
                response = cursor.fetchone()
                print(response)
                return response
    except Exception as error:
        print(f"Ocurrió un error(obtener_cliente()): { error }")
        return None
    finally:
        conn.close()

def editar_cliente(id, nombre):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = f"UPDATE clientes SET nombre = '{nombre}' WHERE id = {id}"
                cursor.execute(QUERY)
                conn.commit()
                return True
    except Exception as error:
        print(f"Ocurrió un error(editar_cliente()): { error }")
        return None
    finally:
        conn.close()

def eliminar_cliente(id):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = f"DELETE FROM clientes WHERE id = {id}"
                cursor.execute(QUERY)
                return True
    except Exception as error:
        print(f"Ocurrió un error(eliminar_cliente()): { error }")
        return None
    finally:
        conn.close()

                
# find_clientes()
# agregar_cliente("Nestor", "Ivan", "@gmail.com", "2026-05-18", 3, 5567890152)
# obtner_cliente(50)
# editar_cliente(12, "Roberto")
eliminar_cliente(12)
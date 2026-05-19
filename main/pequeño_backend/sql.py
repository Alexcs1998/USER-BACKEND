import psycopg2
import psycopg2.extras
from main.config import db_conn
from modelos import Pelicula

#Variables de entorno deben de ir en mayusculas (USER, PASSWORD, DB, HOST)
def agregar_pelicula(pelicula: Pelicula):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                pelicula = (
                    pelicula.name,
                    pelicula.duracion,
                    pelicula.id_genero
                )
                QUERY = f"INSERT INTO pelicula (name, duracion, id_genero) VALUES {pelicula} RETURNING id"
                cursor.execute(QUERY)
                conn.commit()
                response = cursor.fetchone()
                print(response)
                return response
    except Exception as error:
        print(f"Ocurrió un error(agregar_pelicula()): { error }")
        return None
    finally:
        conn.close()

def obtener_peliculas():
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = """SELECT 
                                p.name, p.duracion, g.name 
                           FROM 
                                pelicula p
                           JOIN 
                                genero g
                           ON p.id_genero = g.id; """
                cursor.execute(QUERY)
                response = cursor.fetchall()
                return response
    except Exception as error:
        print(f"Ocurrió un error(obtener_peliculas()): { error }")
        return None
    finally:
        conn.close()

def obtener_pelicula(id):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = f"SELECT * FROM pelicula WHERE id = {id}"
                cursor.execute(QUERY)
                response = cursor.fetchone()
                return response
    except Exception as error:
        print(f"Ocurrió un error(obtener_pelicula()): { error }")
        return None
    finally:
        conn.close()

def eliminar_pelicula(id):
    conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
    try:
        with conn:
            with conn.cursor() as cursor:
                QUERY = f"DELETE FROM pelicula WHERE id = { id };"
                cursor.execute(QUERY)
                conn.commit()
                return True
    except Exception as error:
        print(f"Ocurrió un error(eliminar_pelicula()): { error }")
        return None
    finally:
        conn.close()
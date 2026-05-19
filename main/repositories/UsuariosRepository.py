import psycopg2
import psycopg2.extras
from main.config import db_conn
from main.models import UsuarioModel

class UsuariosRepository:

    QUERY_BASE = """
                SELECT
                    *
                FROM
                    usuarios"""

    def filtro(self, usuarios: UsuarioModel) -> list[tuple] | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = self.QUERY_BASE
                    valores = ()
                    if(usuarios.name or usuarios.last_name or usuarios.email or usuarios.user_name):
                        QUERY = QUERY + " WHERE "
                        if(usuarios.name):
                            QUERY = QUERY + "name = %s AND "
                            valores = valores + (usuarios.name,)
                        if(usuarios.last_name):
                            QUERY = QUERY + "last_name = %s AND "
                            valores = valores + (usuarios.last_name,)
                        if(usuarios.email):
                            QUERY = QUERY + "email = %s AND "
                            valores = valores + (usuarios.email,)
                        if(usuarios.user_name):
                            QUERY = QUERY + "user_name = %s AND "
                            valores = valores + (usuarios.user_name,)
                        QUERY = QUERY[:-5]
                    QUERY = QUERY + " ORDER BY id ASC;"
                    cursor.execute(QUERY, valores)
                    response = cursor.fetchall()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(UsuariosRepository: filtro()): { error }")
            return None
        finally:
            conn.close()

    def post(self, usuario: UsuarioModel) -> tuple | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        INSERT INTO
                            usuarios(name, last_name, email, user_name, password)
                        VALUES (%s,%s,%s,%s,%s)
                        RETURNING id;"""
                    valores = (usuario.name, usuario.last_name, usuario.email, 
                               usuario.user_name, usuario.password)
                    cursor.execute(QUERY, valores)
                    conn.commit()
                    response = cursor.fetchone()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(UsuariosRepository: post()): { error }")
            return None
        finally:
            conn.close()

    def find_by_id(self, id: int) -> tuple | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        SELECT
                            *
                        FROM
                            usuarios
                        WHERE
                            id = %s;"""
                    cursor.execute(QUERY, (int(id),))
                    response = cursor.fetchone()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(UsuariosRepository: find_by_id()): { error }")
            return None
        finally:
            conn.close()

    def delete(self, id: int) -> bool | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        DELETE FROM
                            usuarios
                        WHERE
                            id = %s;"""
                    cursor.execute(QUERY, (int(id),))
                    conn.commit()
                    return True
        except Exception as error:
            print(f"Ocurrió un error(UsuariosRepository: delete()): { error }")
            return None
        finally:
            conn.close()

    def put(self, usuario: UsuarioModel) -> bool | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        UPDATE
                            usuarios
                        SET (name, last_name, email, user_name, password)
                            = (%s,%s,%s,%s,%s)
                        WHERE
                            id = %s;"""
                    valores_update = (usuario.name, usuario.last_name, usuario.email, usuario.user_name, usuario.password, usuario.id)
                    cursor.execute(QUERY, valores_update)
                    conn.commit()
                    return True
        except Exception as error:
            print(f"Ocurrió un error(UsuariosRepository: put()): { error }")
            return None
        finally:
            conn.close()
import psycopg2
import psycopg2.extras
from main.config import db_conn
from main.models import EstacionModel

class EstacionesRepository:

    QUERY_BASE = """
                SELECT
                    *
                FROM
                    estaciones"""
    
    def filtro(self, estaciones: EstacionModel) -> list[tuple] | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = self.QUERY_BASE
                    valores = ()
                    if(estaciones.clave_iata or estaciones.clave_oaci or estaciones.denominacion or 
                       estaciones.zona_especifica or estaciones.adcripcion_dos or estaciones.adcripcion_uno or estaciones.tipo):
                        QUERY = QUERY + " WHERE "
                        if(estaciones.clave_iata):
                            QUERY = QUERY + "clave_iata = %s AND "
                            valores = valores + (estaciones.clave_iata,)
                        if(estaciones.clave_oaci):
                            QUERY = QUERY + "clave_oaci = %s AND "
                            valores = valores + (estaciones.clave_oaci,)
                        if(estaciones.denominacion):
                            QUERY = QUERY + "denominacion = %s AND "
                            valores = valores + (estaciones.denominacion,)
                        if(estaciones.zona_especifica):
                            QUERY = QUERY + "zona_especifica %s AND "
                            valores = valores + (estaciones.zona_especifica,)
                        if(estaciones.adcripcion_dos):
                            QUERY = QUERY + "adcripcion_dos %s AND "
                            valores = valores + (estaciones.adcripcion_dos,)
                        if(estaciones.adcripcion_uno):
                            QUERY = QUERY + "adcripcion_uno %s AND "
                            valores = valores + (estaciones.adcripcion_uno,)
                        if(estaciones.tipo):
                            QUERY = QUERY + "tipo %s AND "
                            valores = valores + (estaciones.tipo,)
                        QUERY = QUERY[:-5]
                    QUERY = QUERY + " ORDER BY id ASC;"
                    cursor.execute(QUERY, valores)
                    response = cursor.fetchall()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(EstacionesRepository: filtro()): { error }")
            return None
        finally:
            conn.close()


    def post(self, estacion: EstacionModel) -> tuple | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        INSERT INTO
                            estaciones(clave_iata, clave_oaci, denominacion, zona_especifica, adcripcion_dos, adcripcion_uno, tipo)
                        VALUES (%s,%s,%s,%s,%s,%s,%s)
                        RETURNING id;"""
                    valores = (estacion.clave_iata, estacion.clave_oaci, estacion.denominacion,
                                estacion.zona_especifica, estacion.adcripcion_dos, estacion.adcripcion_uno, estacion.tipo)
                    cursor.execute(QUERY, valores)
                    conn.commit()
                    response = cursor.fetchone()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(EstacionesRepository: post()): { error }")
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
                            estaciones
                        WHERE
                            id = %s;"""
                    cursor.execute(QUERY, (int(id),))
                    response = cursor.fetchone()
                    return response
        except Exception as error:
            print(f"Ocurrió un error(EstacionesRepository: find_by_id()): { error }")
            return None
        finally:
            conn.close()

    def put(self, estacion: EstacionModel) -> bool | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        UPDATE
                            estaciones
                        SET (clave_iata, clave_oaci, denominacion, zona_especifica, adcripcion_dos, adcripcion_uno, tipo)
                            = (%s,%s,%s,%s,%s,%s,%s)
                        WHERE
                            id = %s;"""
                    valores_update = (estacion.clave_iata, estacion.clave_oaci, estacion.denominacion, estacion.zona_especifica,
                                      estacion.adcripcion_dos, estacion.adcripcion_uno, estacion.tipo, estacion.id)
                    cursor.execute(QUERY, valores_update)
                    conn.commit()
                    return True
        except Exception as error:
            print(f"Ocurrió un error(EstacionesRepository: put()): { error }")
            return None
        finally:
            conn.close()

    def delete(self, id: int) -> bool | None:
        conn = psycopg2.connect(host=db_conn.HOST, database=db_conn.DB, user=db_conn.USER, password=db_conn.PASS)
        try:
            with conn:
                with conn.cursor() as cursor:
                    QUERY = """
                        DELETE
                        FROM
                            estaciones
                        WHERE
                            id = %s;"""
                    cursor.execute(QUERY, (int(id),))
                    conn.commit()
                    return True
        except Exception as error:
            print(f"Ocurrió un error (EstacionesRepository: delete()): { error }")
            return None
        finally:
            conn.close()
                 
                    
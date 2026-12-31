from database.DB_connect import DBConnect
from model.user import User

class Dao:
    def __init__(self):
        pass

    @staticmethod
    def read_all_users():
        print("Executing read from database using SQL query")

        results = []
        cnx = DBConnect.get_connection()

        if cnx is None:
            print("Connection failed")
            return None

        cursor = cnx.cursor(dictionary=True)

        query = """ SELECT * FROM Users """

        cursor.execute(query)

        for row in cursor:
            user = User(
                row["user_id"],
                row["votes_funny"],
                row["votes_useful"],
                row["votes_cool"],
                row["name"],
                row["average_stars"],
                row["review_count"]
            )

            results.append(user)

        cursor.close()
        cnx.close()

        return results

    @staticmethod
    def get_users(n_bus):  # i nodi, con l'indice di produttività
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT r.user_id
                   FROM Reviews r
                   GROUP BY r.user_id
                   HAVING COUNT(DISTINCT r.business_id) = %s"""
        cursor.execute(query, (n_bus,))

        for row in cursor:
            result.append(row["user_id"])

        cursor.close()
        conn.close()
        return result

    def get_business_comune(n_bus):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT r1.user_id AS user1, r2.user_id AS user2,
                          COUNT(DISTINCT r1.business_id) AS peso
                   FROM Reviews r1, Reviews r2
                   WHERE r1.business_id = r2.business_id
                   AND r1.user_id < r2.user_id
                   GROUP BY r1.user_id, r2.user_id"""
        cursor.execute(query, (n_bus,))

        for row in cursor:
            result.append(row["user1"], row["user2"], row["peso"])

        cursor.close()
        conn.close()
        return result


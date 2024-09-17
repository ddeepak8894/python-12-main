
# file io without exception handling -- bad programming practice
def function1():
    f = open("myfile.txt")
    text = f.read()
    print("Text from file:\n", text)
    f.close()


# function1()


# file io with exception handling -- better programming practice
# however, code is more complex
def function2():
    try:
        f = None
        f = open("myfile.txt")
        text = f.read()
        print("Text from file:\n", text)
    except Exception as e:
        print("Error Occurred :", e)
    finally:
        if f:
            f.close()


# function2()


# handling resources using "with" statement -- best programming practice
def function3():
    try:
        with open("myfile.text") as f:
            text = f.read()
            print("Text from file:\n", text)
        # f.close() is called automatically at the end of "with" block
    except Exception as e:
        print("Error Occurred :", e)


# function3()


def function4():
    import json
    import mysql.connector
    # python dictionary --> json.dumps() --> json string
    # json string --> json.loads() --> python dictionary
    try:
        # read mysql db config from configuration file
        db_conf = dict()
        with open("dbconfig.json") as cf:
            text = cf.read()
            db_conf = json.loads(text)
            # print("MySQL Db Config :", db_conf)

        # create the mysql connection using config
        with mysql.connector.connect(**db_conf) as con:
            with con.cursor() as cur:
                cur.execute("SELECT VERSION()")
                result = cur.fetchone()
                print("MySQL Db Version :", result)
            # cur.close() auto called at the end of "with"
        # con.close() auto called at the end of "with"
    except Exception as e:
        print(e)


# function4()

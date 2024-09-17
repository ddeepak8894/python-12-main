import pandas as pd


def function1():
    p1 = {"name": "James", "age": 65, "addr": "London"}
    p2 = {"name": "Superman", "age": 60, "addr": "Crypton"}
    p3 = {"name": "Batman", "age": 45, "addr": "Gotham"}
    p4 = {"name": "Panther", "age": 50, "addr": "Wakhanda"}
    s1 = pd.Series(p1)
    s2 = pd.Series(p2)
    s3 = pd.Series(p3)
    s4 = pd.Series(p4)
    df = pd.DataFrame([s1, s2, s3, s4])
    print(df)


# function1()


def function2():
    heros_list = [
        {"name": "James", "age": 65, "addr": "London"},
        {"name": "Superman", "age": 60, "addr": "Crypton"},
        {"name": "Batman", "age": 45, "addr": "Gotham"},
        {"name": "Panther", "age": 50, "addr": "Wakhanda"}
    ]
    heros_df = pd.DataFrame(heros_list)
    print(heros_df)
    print("type of heros_df :", type(heros_df)) # <class 'pandas.core.frame.DataFrame'>
    print("num of items :", heros_df.size) # 12 = 3 columns x 4 rows
    print("dtype of items :", heros_df.dtypes) # name: object, age: int64, addr: object
    print("dim :", heros_df.ndim) # 2
    print("shape :", heros_df.shape) # (4,3)
    print("keys :", heros_df.keys()) # ['name', 'age', 'addr']
    print("values :", heros_df.values) # list of lists
    print("type of values :", type(heros_df.values)) # class 'numpy.ndarray'
    print("columns of df :", heros_df.columns) # like keys
    heros_df.info()
    print("descriptive stats of numerical columns :")
    print(heros_df.describe())


# function2()


def function3():
    heros_list = [
        {"name": "James", "age": 65, "addr": "London", "code": 7},
        {"name": "Superman", "age": 60, "addr": "Crypton", "power": "Fly"},
        {"name": "Batman", "age": 45, "addr": "Gotham", "like": "Dark"},
        {"name": "Panther", "age": 50, "addr": "Wakhanda"}
    ]
    heros_df = pd.DataFrame(heros_list)
    print(heros_df)
    print("type of heros_df :", type(heros_df)) # <class 'pandas.core.frame.DataFrame'>
    print("num of items :", heros_df.size) # 12 = 3 columns x 4 rows
    print("dtype of items :", heros_df.dtypes) # name: object, age: int64, addr: object
    print("dim :", heros_df.ndim) # 2
    print("shape :", heros_df.shape) # (4,3)
    print("keys :", heros_df.keys()) # ['name', 'age', 'addr']
    print("values :", heros_df.values) # list of lists
    print("type of values :", type(heros_df.values)) # class 'numpy.ndarray'
    print("columns of df :", heros_df.columns) # like keys
    heros_df.info()
    print("descriptive stats of numerical columns :")
    print(heros_df.describe())


# function3()


def function4():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df)
    print("shape :", emp_df.shape)
    print("descriptive stats: \n", emp_df.describe())
    print("data types :\n", emp_df.dtypes)
    print("type of df :", type(emp_df)) # <class 'pandas.core.frame.DataFrame'>


function4()


def function5():
    emp_df = pd.read_csv("./emps.csv")
    print("full dataframe :") # (if not too large)
    print(emp_df)
    print("display first 5 rows :")
    print(emp_df.head())
    print("display last 3 rows :")
    print(emp_df.tail(3))
    print("display 7 to 11 rows :")
    print(emp_df.head(11).tail(5))


# function5()


def function6():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df)
    # check if contains null values in df
    print(emp_df.isna())
    # delete all rows with null values
    emp1_df = emp_df.dropna()
    print(emp1_df)
    # delete all columns with null values (not commonly used in data analysis)
    emp2_df = emp_df.dropna(axis=1)
    print(emp2_df)
    # delete all rows with null values -- inplace (no new df created)
    emp_df.dropna(inplace=True)
    print(emp_df)


# function6()


def function7():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df)
    # nulls replaced by zeros
    emp1_df = emp_df.fillna(0.0)
    print(emp1_df)
    # replace mgr null=-1, sal null=0, comm null=0
    emp2_df = emp_df.fillna({
        "mgr": -1,
        "sal": 0.0,
        "comm": 0.0
    })
    print(emp2_df)


# function7()


def function8():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df, "\n")
    # find duplicates (based on all columns)
    dup_df = emp_df.duplicated() # Series of True (dup)/False(not dup)
    print(dup_df, "\n")
    # find duplicates (based on "sal" column)
    dup_sal_df = emp_df.duplicated("sal") # Series of True (dup)/False(not dup)
    print(dup_sal_df, "\n")
    # drop duplicates (based on "sal" column)
    new_emp_df = emp_df.drop_duplicates("sal", keep="last")
    print(new_emp_df)


# function8()


def function9():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df, "\n")
    # modify sal col for 12th row (0-index) -- inplace
    emp_df.loc[12, "sal"] = 2535.5
    emp_sal = emp_df.loc[12, "sal"]
    print("sal of 12th row :", emp_sal) # 2535.5
    # each column in dataframe is a series
    x = emp_df["sal"]
    print("type of emp_df['sal'] :", type(x)) # class 'pandas.core.series.Series'
    print("type of series value :", type(x.values)) # class 'numpy.ndarray'
    print(emp_df["sal"])
    # set of columns from dataframes --> dataframe
    sel_df = emp_df[["ename", "job", "sal"]]
    print("type of sel_df :", type(sel_df))
    print(sel_df)


# function9()


def function10():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df, "\n")

    # change sal of all emps to 1000, whose sal is below 1000
    poor_emp_idx_df = emp_df["sal"] < 1000
    print(poor_emp_idx_df, "\n")

    emp_df.loc[poor_emp_idx_df, "sal"] = 1000
    print(emp_df, "\n")

    # increase comm of all SALESMAN by 100.
    emp_df.loc[emp_df["job"] == "SALESMAN", "comm"] = emp_df["comm"] + 100
    print(emp_df, "\n")

    # add new column "dname" => 10:"ACCOUNTING", 20:"RESEARCH", 30:"SALES", 40:"OPERATIONS"
    emp_df["dname"] = emp_df["deptno"].map({
        10: "ACCOUNTING",
        20: "RESEARCH",
        30: "SALES",
        40: "OPERATIONS"
    })
    print(emp_df)

    # add new column "bonus" = sal * 0.10
    emp_df["bonus"] = emp_df["sal"] * 0.10
    print(emp_df)


# function10()


def function11():
    emp_df = pd.read_csv("./emps.csv")
    print(emp_df, "\n")

    # applymap() "was" preferred to perform operation (func) on multiple columns (DataFrame)
    # newer Python, applymap() deprecated -- Use map() fn.
    # emp_df[["ename", "job"]] = emp_df[["ename", "job"]].applymap(lambda x: x.lower())
    emp_df[["ename", "job"]] = emp_df[["ename", "job"]].map(lambda x: x.lower())
    print(emp_df, "\n")

    def calc_bonus(row):
        if row["job"] == "salesman":
            return row["sal"] * 0.10
        if row["job"] == "president":
            return row["sal"] * 0.15
        if row["job"] == "manager":
            return row["sal"] * 0.20
        if row["job"] == "analyst":
            return row["sal"] * -0.25
        return row["sal"] * 0.05

    # apply() can be used to perform operations on rows or columns.
    emp_df["bonus"] = emp_df.apply(calc_bonus, axis=1)
    print(emp_df)

    emp_df["sal_pay"] = emp_df["sal"] + emp_df["comm"].fillna(0) + emp_df["bonus"]
    print(emp_df)


function11()


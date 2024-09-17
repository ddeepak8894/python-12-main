import matplotlib.pyplot as plt
import pandas as pd


# scatter plot -- need x axis data and y axis data
#   draw points on the chart
def function1():
    x = [1, 2, 3, 4, 5, 6, 7, 8]
    y = [10, 25, 38, 43, 60, 74, 83, 91]
    plt.scatter(x, y)
    plt.show()


# function1()


# line chart -- x axis data and y axis data
#   draw lines connecting the consecutive points on the chart
def function2():
    x = [1, 2, 3, 4, 5, 6, 7, 8]
    y = [10, 25, 38, 43, 60, 74, 83, 91]
    plt.plot(x, y)
    plt.show()


# function2()

# bar chart -- x axis labels and y axis numeric data
#   drawing the bars
def function3():
    x = ["Prod1", "Prod2", "Prod3", "Prod4", "Prod5", "Prod6", "Prod7", "Prod8"]
    y = [10, 25, 38, 43, 60, 74, 83, 91]
    plt.bar(x, y)
    plt.show()


# function3()


# chart customization
#   markers: to mark the data points: 'o', 'x', 'X', '+', '*', ...
#   linestyle/ls: solid, dashed, dotted, ...
#   linewidth/lw: width in pixels
#   color: line and chart color
#   mfc: marker face color (filled color)
#   mec: marker edge color (outline color)
#   xlabel(), ylabel(): x and y axis labels
#   title() -- chart title
def function4():
    x = [1, 2, 3, 4, 5, 6, 7, 8]
    y = [10, 25, 38, 43, 60, 74, 83, 91]
    # plot() -- line chart
    plt.plot(x, y, 'o', ls='solid', lw=4, color='red', mfc='blue', mec='black')
    font = {"color": "blue", "size": 14, "family": "serif"}
    plt.xlabel("Weeks", fontdict=font)
    plt.ylabel("Sales", fontdict=font)
    font = {"color": "red", "size": 24}
    plt.title("Weekly Sales Report", fontdict=font)
    plt.tight_layout()
    plt.show()
    # plt.savefig("func4.png")


# function4()


def function5():
    y1 = [10, 25, 38, 43, 60, 74, 83, 91]
    y2 = [23, 30, 15, 65, 55, 48, 72, 85]
    y3 = [56, 65, 43, 23, 34, 20, 39, 50]
    plt.plot(y1, 'o', ls='solid', color='red')
    plt.plot(y2, 'o', ls='solid', color='green')
    plt.plot(y3, 'o', ls='solid', color='blue')
    plt.tight_layout()
    plt.show()


# function5()


def function6():
    y1 = [10, 25, 38, 43, 60, 74, 83, 91]
    y2 = [23, 30, 15, 65, 55, 48, 72, 85]
    y3 = [56, 65, 43, 23, 34, 20, 39, 50]
    y4 = [26, 15, 73, 33, 94, 40, 99, 70]
    # chart1 from 2x2 charts
    plt.subplot(2, 2, 1)
    plt.plot(y1, 'o', ls='solid', color='red')
    plt.title("Product 1 Sales")

    # chart2 from 2x2 charts
    plt.subplot(2, 2, 2)
    plt.plot(y2, 'o', ls='solid', color='green')
    plt.title("Product 2 Sales")

    # chart3 from 2x2 charts
    plt.subplot(2, 2, 3)
    plt.plot(y3, 'o', ls='solid', color='blue')
    plt.title("Product 3 Sales")

    # chart4 from 2x2 charts
    plt.subplot(2, 2, 4)
    plt.plot(y4, 'o', ls='solid', color='hotpink')
    plt.title("Product 4 Sales")

    plt.suptitle("Product Sales")
    plt.tight_layout()
    plt.show()


# function6()


def function7():
    fruits = ['apple', 'blueberry', 'cherry', 'orange']
    counts = [40, 100, 30, 55]
    fruit_colors = ['red', 'blue', 'red', 'orange']
    color_labels = ['Red', 'Blue', '_Red', 'Orange']
    # starting with _ will not be displayed in legend.
    plt.xlabel("Fruits")
    plt.ylabel("Stock")
    plt.title("Fruit Stock Chart")

    plt.bar(fruits, counts, color=fruit_colors, label=color_labels)
    plt.legend(title="Fruit Colors")
    plt.tight_layout()
    plt.show()


# function7()


def function8():
    df = pd.read_csv("emps.csv")
    # df["sal"].notna() --> boolean indexes: True for valid sal and False for null sal.
    df = df[df["sal"].notna()]
    df.sort_values(["deptno", "sal"], ascending=[True, False], inplace=True)
    print(df)

    plt.bar(df["ename"], df["sal"])
    plt.show()


# function8()


def function9():
    df = pd.read_csv("emps.csv")
    df = df[df["sal"].notna()]
    plt.pie(df["sal"], labels=df["ename"], shadow=True)
    plt.tight_layout()
    plt.show()


# function9()


def function10():
    df = pd.read_csv("emps.csv")
    df = df[df["sal"].notna()]
    df = df.groupby(["job"])["sal"].sum()
    print("result :", type(df))
    print(df.values)
    explode = [0.1] * df.size
    # explode = [0.0, 0.0, 0.0, 0.2, 0.0]
    plt.pie(df, labels=df.keys(), shadow=True, explode=explode, autopct=lambda x: f"${x * df.sum() / 100:.0f}")
    # plt.pie(df, labels=df.keys(), shadow=True, explode=explode, autopct=lambda x: f"{x:.0f}%")
    plt.tight_layout()
    plt.show()


function10()


def function11():
    import seaborn as sns
    df = pd.read_csv("Advertising.csv")
    sns.pairplot(df)
    plt.show()


# function11()


# histogram counts number of repetition of the values.
#   bins=10 -- all values are divided into 10 groups and count of each group is shown
def function12():
    df = pd.read_csv("Advertising.csv")
    plt.hist(df["sales"], bins=10)
    plt.show()


# function12()

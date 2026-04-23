import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

connection = sqlite3.connect("northwind.db")

def best_employee():

    query = '''                 
                SELECT FirstName || ' ' || LastName as Employee, SUM(r.Reward) as Productivity FROM Employees e
                INNER JOIN Rewards r ON e.EmployeeID = r.EmployeeID
                GROUP BY e.EmployeeID
                ORDER BY Productivity DESC
            '''
    
    res = pd.read_sql_query(query, connection)
    res.plot.barh(x="Employee", y="Productivity")
    plt.title("Best employees")
    plt.xlabel("Productivity")
    plt.ylabel("Employee")
    plt.grid(axis="x")
    plt.xticks(rotation=90)
    plt.xticks(range(0, res["Productivity"][0], 500))
    plt.tight_layout()
    plt.show()

def orders_per_month():
    query = '''
                SELECT strftime('%Y-%m', OrderDate) as date, 
                COUNT(*) as quantity FROM Orders
                GROUP BY date
                ORDER BY date 
            '''

    res = pd.read_sql_query(query, connection)
    res.plot.line(x="date", y="quantity", marker="o", grid=True)
    plt.title("Orders per month")
    plt.xlabel("Date")
    plt.ylabel("Quantity")
    plt.yticks(res["quantity"])
    plt.tight_layout()
    plt.show()

def selled_products():

    query = '''
                SELECT ProductName || ' - $' || Price as Prices, SUM(o.Quantity) as Sells FROM Products p
                INNER JOIN OrderDetails o ON p.ProductID = o.ProductID
                GROUP BY p.ProductName
                ORDER BY Sells DESC
                LIMIT 10
            '''
    res = pd.read_sql_query(query, connection)
    res.plot.scatter(x="Prices", y="Sells")
    plt.title("Top 10 most selled products")
    plt.xlabel("Products")
    plt.ylabel("Sells")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()

def selled_products_per_country():
    query = '''
                SELECT Country, COUNT(*) as Sells FROM Customers c
                INNER JOIN Orders o ON c.CustomerID = o.CustomerID
                GROUP BY  c.Country
                ORDER BY Sells DESC
                LIMIT 10
            '''
    res = pd.read_sql_query(query, connection)
    res.plot.pie(y="Sells", labels=res["Country"], autopct='%1.1f%%', legend=False)
    plt.title("Top 10 country per costumers")
    plt.tight_layout()
    plt.show()

best_employee()
orders_per_month()
selled_products()
selled_products_per_country()

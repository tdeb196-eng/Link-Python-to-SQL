import pymysql
#-------------------------------------------First step create connection wit SQL---------
#conn_obj=mysql.connector.connect(
conn_obj=pymysql.connect(
    host="localhost",
    user="root",
    password="#######",  # SQL server password
    database="Authenticator")
cur_obj=conn_obj.cursor()   # cursor used in SQL
#----------------------------------------------------------------------------------------
#Define function data_entry_sql  (Send data to SQL from python) P -> S
def data_entry_sql(Full_name, Address, Ph_number, User_id, Password_):

    # Build SQL query with user-provided name using LIKE operator
    sql = ("INSERT INTO Cust_details (Full_name, Address, Ph_number, User_id, Password_) VALUES (%s, %s, %s, %s,%s)") # 1:00
    data = (Full_name, Address, Ph_number, User_id, Password_)# Data store here provided by user & enter into %S

    try:
        cur_obj.execute(sql, data)   #SQL query & stored date input
        print("Customer entry sucessfully. ")
        conn_obj.commit()
    except pymysql.connect.Error as e:
        print("Error inserting data into SQL:")
        conn_obj.rollback()

#Define function data_retrieve (Bring data to python from SQL) p <- S
def data_retrieve(User_id):
    # Build the query with user-provided name using LIKE operator
    #select * from Cust_details WHERE User_id = 'Rahul_Das';
    query = f"select * from Cust_details WHERE User_id ='{User_id}'"


    try:
        cur_obj.execute(query)      # executed SQL query by python.
        result = cur_obj.fetchone()    # Once user id match information will store in result.
        conn_obj.commit()                  # Fetchone will take one id, Not any duplicate id.
    except pymysql.connect.Error as e:
        print("Error retrieving data from MySQL:", e)
        conn_obj.rollback()
    return result


def login():
    User_id = input("Enter your user id:- ")
    Cust_details_from_Database = data_retrieve(User_id)  # retrieve function called here & store in variable
    # print(Cust_details_from_Database)

    if Cust_details_from_Database:  # if any value present in Tuple
        pwd_db = Cust_details_from_Database[-1]
        pwd_cust = input("Please enter your Password:-  ")

        if pwd_db == pwd_cust:
            print("Acess granted.")
            print(Cust_details_from_Database)
        else:
            print("Wrong user_id or Password.")
    else:
        print("User id is not present.Try again")  # when User id is not present in data base.

#-------------------------------Logic start from here--------------------------------------
print("Welcome to RDP Demo application")
res = input("1.New user registration.\n2.Existing user login.\nSelect from here:-  ")
if res == '1':
    print("New user registration.")
    Full_name = input("Please enter your full name:- ").strip().upper()
    Address = input("Please enter your address:- ").strip().upper()
    Ph_number = input("Please enter your Phone number:- ")
    User_id = input("Please set your user id:- ")
    cust_details =data_retrieve(User_id)
    if not(cust_details):     #  If same user_id is not retrieved,then new user_id taken.& all info insert.
        Password_ = input("Please set your password:- ")
        data_entry_sql(Full_name, Address, Ph_number,User_id, Password_)
        login()
    else:
        print("User_id already present in DB.")

elif res == '2':
    print("Existing user.")
    login()

else:
    print("Invalid entry.Please enter from above menu.")

conn_obj.close()  # close te SQL after function has run.

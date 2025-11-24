#Billing with db
import mysql.connector

conn_obj=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="26Ta1296##",
    database="retail_cash_counter"
)
cur_obj=conn_obj.cursor()
def data_entry(u_id,name,ph_no,desig,p_wd):
    sql="insert into employee (user_id,full_name,mob_no,designation,p_word) values(%s,%s,%s,%s,%s)"
    data=(u_id,name,ph_no,desig,p_wd)
    try:
        cur_obj.execute(sql,data)
        print("Data inserted")
        conn_obj.commit()
    except mysql.connector.Error as e:
        print("Error inserting data",e)
        conn_obj.rollback()
def registration():
    print("Fill up the details for registration")
    u_id = input("Enter the user ID").strip()
    name = input("Enter the full name").strip().upper()
    ph_no = input("Enter the phone number").strip()
    desig = input("Enter the designation").strip().upper()
    p_wd = input("Enter the password").strip()
    data_entry(u_id, name, ph_no, desig, p_wd)

def data_retrieve_m(user_idl):
    query=f"select * from employee where user_id=\'{user_idl}\' and designation='manager'"
    try:
        cur_obj.execute(query)
        result=cur_obj.fetchone()
        conn_obj.commit()
        return result
    except mysql.connector.Error as e:
        print("Error retrieving data",e)
        conn_obj.rollback()
def data_retrieve_c(user_idc):
    query=f"select * from employee where user_id=\'{user_idc}\' and designation='cashier'"
    try:
        cur_obj.execute(query)
        result=cur_obj.fetchone()
        conn_obj.commit()
        return result
    except mysql.connector.Error as e:
        print("Error retrieving data",e)
        conn_obj.rollback()
options=input("Please choose the below options:\nTo start the process click Y->:\nTo register of an employee click E->:").strip().upper()
if options=="Y":
    print("Start the process here")
    #------------main part-----------
    def manager(offer=0):
        final_bill_formula = lambda total_mrp: total_mrp * (100 - offer) / 100
        return final_bill_formula
#---------------------------------manager part-----------------------------
    user_idl = input("Enter the user id here").strip()
    pwdl = input("Enter the password here").strip()
    details_from_db = data_retrieve_m(user_idl)
    if details_from_db:
        if details_from_db[-1] == pwdl:
            print("Hey, Manager you have logged In successfully")
            offer = int(input("Enter the percentage of offer?"))
            fbf = manager(offer)
        else:
            print("Login failed: Invalid User ID & Password")
    else:
        print("Invalid User ID & password or no offer to insert")
        fbf = manager()

#----------------------------------cashier part----------------------------------

    user_idc=input("Enter the user id here").strip()
    pwdc=input("Enter the password here").strip()
    details_from_cdb=data_retrieve_c(user_idc)
    if details_from_cdb:
        if details_from_cdb[-1] == pwdc:
            print("Hey Cashier, you have Logged In successfully")
            total_bill_amount = 0
            while True:
                product = float(input("Enter the product price here:"))
                quantity = int(input("Enter the quantity here:"))
                total_bill = product * quantity
                total_bill_amount = total_bill_amount + total_bill
                res = input("Please click on N to quit or click any key to continue").strip().upper()
                if res == "N":
                    break
                else:
                    print("Please continue")
            total_payable_amount = fbf(total_bill_amount)
            print(total_payable_amount)
        else:
            print("Login failed: Invalid User ID & Password")
    else:
        print("Login failed: Invalid User ID & Password")

elif options=="E":
    registration()
else:
    print("Invalid option, Thank you!")
conn_obj.close()













import logging as lg
lg.basicConfig(filename="app.log",
               level=lg.DEBUG,
               format = "[%(asctime)s - %(levelname)s] - %(message)s")
#operations
operations = (
    "1.Balance Enquiry\n",
    "2.Withdrawl\n",
    "3.Deposit\n",
    "4.Transfer\n",
    "5.History\n",
    "6.Exit"    
)

#accounts table
account_details = {
    78907890 : 2923,
    12345678 : 2345
    }
#users table
users_table = {
    78907890:['SAI LIKHITH','Date of Birth',1000],
    12345678:['SUHAIB',"28-11-2004",1250]
               }
#transaction table
transaction_table={
    78907890:[],
    12345678:[]
}
      

#checking user login
def check_login(account_no:int, pin:int):
    #check user is present in the accounts table
    if account_no in account_details:
        #check pin is correct
        if account_details[account_no] == pin:
            lg.info("User successfully Loged in")
            return True
        else:
            lg.warning("Incorrect Login Credentials")
    else:
        lg.warning("User not found")
        return False

#balance function
def Balance_enquiry(account_no):
    lg.debug("User in Balance page")
    if account_no in users_table:
        amount=users_table[account_no][2]
        lg.info(f"{account_no} user current amount {amount}")
        print(f"{account_no} user current amount {amount}")
    else:
        lg.warning("User not found")
        print("User not found")
        
#withdrawl function
def withdrawl(account_no):
    lg.debug("User in Withdrawl page")
    amount=users_table[account_no][2]
    withdraw_amount = int(input("Enter the withdrawl amount: "))
    if withdraw_amount >= amount:
        users_table[account_no][2]-= withdraw_amount
        lg.info(f"{withdraw_amount} withdraw successfully and current amount {users_table[account_no][2]}")
        print(f"{withdraw_amount} withdraw successfully and current amount {users_table[account_no][2]}")
    else:
        lg.warning("Insufficcient amount")  
        print("Insufficient amount") 
    
#deposit function
def deposit(account_no):
    lg.debug("User in Deposit page")
    deposit_amount = int(input("Please enter withdraw amount: "))
    users_table[account_no][2] += deposit_amount
    lg.info(f"{deposit_amount} deposit successfully and current amount {users_table[account_no][2]}")
    print(f"{deposit_amount} deposit successfully and current amount {users_table[account_no][2]}")
    
#transfer function
def transfer(account_no:int):
    lg.debug("User in Transfer page")
    transfer_account =int(input("Enter the account number: "))
    transfer_amount = int(input("Enter the transfer amount: "))
    lg.info(f'Receiver account is{transfer_account} and amount is {transfer_amount}')
    current_amount = users_table[account_no][2]
    if transfer_account in users_table:
        if transfer_amount <= current_amount:
            users_table[account_no][2] -= transfer_amount
            users_table[transfer_account][2] += transfer_amount
            lg.info(f"{transfer_amount} transfer successfully from {account_no} to {users_table[account_no][2]}")
            print(f"{transfer_amount} transfer successfully from {account_no} to {users_table[account_no][2]}")
        else:
            lg.warning("Insufficient amount")
            print("Insufficient amount")
    else:
        lg.warning(f"{transfer_account} user not found")
        print(f"{transfer_account} user not found")
    
#history function
def history(account_no):
    lg.debug("User in History page")
    print("Successfully exited from FastPay Application")
    print("Thanks for using FastPay Application")
    print("Function developing under processing")
    
#exit function
def exit_fun():
    lg.debug("User in Exit page")
    print("Successfully exited from FastPay Application")
    print("Thanks for using FastPay Application")
    
#select operation
def choose_operation(account_no: int, choice: int):
    val = False
    if choice == 1:
        Balance_enquiry(account_no=account_no)
    elif choice == 2:
        withdrawl(account_no=account_no)
    elif choice == 3:
        deposit(account_no=account_no)
    elif choice == 4:
        transfer(account_no=account_no)
    elif choice == 5:
        history(account_no=account_no)
    elif choice == 6:
        val= exit_fun()
    else:
        print("Invalid Choice, Please select between 1-6")
    if val:
        return val   

#main function
if __name__ == "__main__":
    print("Welcome to the online FastPay Banking Application")
    lg.info("Welcome to the online FastPay Banking Application")
    account_no=int(input("Please,enter your Account number: "))
    pin=int(input("Please, enter your pin: "))
    lg.info(f"user account number is{account_no} and pin is {pin}")
    while True:
        if check_login(account_no=account_no, pin=pin):
            print(*operations)
            lg.info(operations)
            choice=int(input("select operation(1-6): "))
            exit_fun_val=choose_operation(account_no=account_no, choice= choice)
            if exit_fun_val:
                break
        else:
            lg.warning(f"Login Credentials Incorrect{account_no} and {pin}")
            print(f"Login Credentials Incorrect{account_no} and {pin}")
            break
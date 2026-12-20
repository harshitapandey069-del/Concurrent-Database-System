from dbms_module.transactions import deposit

try:
    deposit(1, 1000)
    print("Deposit Successful")

except Exception as e:
    print("Error:", e)
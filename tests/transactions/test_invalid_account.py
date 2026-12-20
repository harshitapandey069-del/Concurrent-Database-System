from dbms_module.transactions import deposit

try:
    deposit(999, 1000)
    print("Deposit Successful")

except Exception as e:
    print("Error:", e)
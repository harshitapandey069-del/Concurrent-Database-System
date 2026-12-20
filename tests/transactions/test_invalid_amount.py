from dbms_module.transactions import deposit

try:
    deposit(1, -500)
    print("Deposit Successful")

except Exception as e:
    print("Error:", e)
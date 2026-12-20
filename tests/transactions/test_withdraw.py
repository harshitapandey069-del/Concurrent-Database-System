from dbms_module.transactions import withdraw

try:
    withdraw(2, 2000)
    print("Withdrawal Successful")

except Exception as e:
    print("Error:", e)
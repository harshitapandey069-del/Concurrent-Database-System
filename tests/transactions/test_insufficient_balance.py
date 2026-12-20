from dbms_module.transactions import withdraw

try:
    withdraw(3, 10000)
    print("Withdrawal Successful")

except Exception as e:
    print("Error:", e)
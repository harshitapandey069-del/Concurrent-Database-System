from dbms_module.transactions import transfer

try:
    transfer(3, 4, 3000)
    print("Transfer Successful")

except Exception as e:
    print("Error:", e)
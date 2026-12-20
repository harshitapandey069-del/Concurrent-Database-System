from decimal import Decimal
from dbms_module.database import get_connection


def save_transaction(cursor, account_id, amount,
                     transaction_type, target_account_id=None):

    query = """
        INSERT INTO transactions
        (account_id, target_account_id, amount,
         transaction_type, status)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        account_id,
        target_account_id,
        amount,
        transaction_type,
        "SUCCESS"
    ))
    return cursor.lastrowid


def deposit(account_id, amount):

    amount = Decimal(str(amount))

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Invalid amount")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_id = %s FOR UPDATE",
            (account_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Account not found")

        cursor.execute(
            "UPDATE accounts SET balance = balance + %s WHERE account_id = %s",
            (amount, account_id)
        )

        transaction_id = save_transaction(
            cursor, account_id, amount, "DEPOSIT"
        )

        connection.commit()
        return transaction_id

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def withdraw(account_id, amount):

    amount = Decimal(str(amount))

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Invalid amount")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_id = %s FOR UPDATE",
            (account_id,)
        )

        account = cursor.fetchone()

        if account is None:
            raise ValueError("Account not found")

        if account[0] < amount:
            raise ValueError("Insufficient balance")

        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_id = %s",
            (amount, account_id)
        )

        transaction_id = save_transaction(
            cursor, account_id, amount, "WITHDRAW"
        )

        connection.commit()
        return transaction_id

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def transfer(source_id, target_id, amount):

    amount = Decimal(str(amount))

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Invalid amount")

    if source_id == target_id:
        raise ValueError("Both accounts cannot be the same")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        first_id = min(source_id, target_id)
        second_id = max(source_id, target_id)

        cursor.execute(
            "SELECT account_id, balance FROM accounts WHERE account_id = %s FOR UPDATE",
            (first_id,)
        )

        first = cursor.fetchone()

        cursor.execute(
            "SELECT account_id, balance FROM accounts WHERE account_id = %s FOR UPDATE",
            (second_id,)
        )

        second = cursor.fetchone()

        if first is None or second is None:
            raise ValueError("Account not found")

        balances = {
            first[0]: first[1],
            second[0]: second[1]
        }

        if balances[source_id] < amount:
            raise ValueError("Insufficient balance")

        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_id = %s",
            (amount, source_id)
        )

        cursor.execute(
            "UPDATE accounts SET balance = balance + %s WHERE account_id = %s",
            (amount, target_id)
        )

        transaction_id = save_transaction(
            cursor, source_id, amount, "TRANSFER", target_id
        )

        connection.commit()
        return transaction_id

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
def get_all_transactions():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                transaction_id,
                account_id,
                target_account_id,
                amount,
                transaction_type,
                status,
                created_at
            FROM transactions
            ORDER BY transaction_id DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
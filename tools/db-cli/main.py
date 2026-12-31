import os
from decimal import Decimal
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg import sql

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

def connect_to_database():
    connection = psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        connect_timeout=5
    )
    return connection


def display_name():
    print("ReliefRoot Database CLI")


def display_menu():
    print("1. List all database tables")
    print("2. View records from a table")
    print("3. Search records")
    print("4. View database statistics")
    print("5. Exit")
    print("6. About ReliefRoot CLI")


def display_about():
    print("ReliefRoot CLI is a Python tool for interacting with the ReliefRoot PostgreSQL database.")


def display_records(records, column_names, table_name):
    sensitive_columns = {
        "session": {"sid", "sess"},
        "User": {"password", "passwordHash", "resetToken"}
    }

    for record_number, record in enumerate(records, start=1):
        print(f"\nRecord {record_number}:")

        for column_name, value in zip(column_names, record):
            if column_name in sensitive_columns.get(table_name, set()):
                value = "[REDACTED]"

            elif isinstance(value, Decimal):
                value = f"{value:.2f}"

            print(f"  {column_name}: {value}")


def list_tables():
    with connect_to_database() as connection, connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_name != '_prisma_migrations'
            AND table_name != 'session'
            ORDER BY table_name;
        """)
        tables = cursor.fetchall()

    table_names = []
    print("Database tables:")
    for number, table in enumerate(tables, start=1):
        table_names.append(table[0])
        print(f"{number}. {table[0]}")
    return table_names

def view_records():
    print("View table records")
    available_tables = list_tables()

    selection = input("Select a table number: ").strip()

    try:
        table_number = int(selection)
    except ValueError:
        print("ERROR: Invalid table number.")
        return

    if table_number < 1 or table_number > len(available_tables):
        print("ERROR: Invalid table number.")
        return

    table_name = available_tables[table_number - 1]

    with connect_to_database() as connection, connection.cursor() as cursor:
        query = sql.SQL("SELECT * FROM {} LIMIT 10;").format(
            sql.Identifier(table_name)
        )

        cursor.execute(query)
        records = cursor.fetchall()
        column_names = [column.name for column in cursor.description]

        if records:
            display_records(records, column_names, table_name)
        else:
            print(f"No records found in '{table_name}'.")



def search_records():
    print("Search database records")
    table_name = input("Enter table name: ").strip()

    if not table_name:
        print("ERROR: Table name cannot be empty.")
        return

    with connect_to_database() as connection, connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_name = %s;
        """, (table_name,))

        result = cursor.fetchone()

        if result:
            print(f"Table '{table_name}' found!")
            column_name = input("Enter column name: ").strip()

            if not column_name:
                print("ERROR: Column name cannot be empty.")
                return

            cursor.execute("""
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public'
                AND table_name = %s
                AND column_name = %s;
            """, (table_name, column_name))

            column_result = cursor.fetchone()

            if column_result:
                print(f"Column '{column_name}' found in table '{table_name}'!")
                search_value = input("Enter search value: ").strip()

                if not search_value:
                    print("ERROR: Search value cannot be empty.")
                    return

                query = sql.SQL(
                    "SELECT * FROM {} WHERE {}::text ILIKE %s LIMIT 10;"
                ).format(
                    sql.Identifier(table_name),
                    sql.Identifier(column_name)
                )

                cursor.execute(query, (f"%{search_value}%",))
                records = cursor.fetchall()

                column_names = [column.name for column in cursor.description]

                if records:
                    display_records(records, column_names, table_name)
                else:
                    print(f"No records found matching '{search_value}'.")

            else:
                print(f"Column '{column_name}' does not exist in table '{table_name}'.")

        else:
            print(f"Table '{table_name}' does not exist.")


def view_database_statistics():
    print("\nReliefRoot Database Statistics")
    print("-" * 30)

    with connect_to_database() as connection, connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_type = 'BASE TABLE'
            AND table_name != '_prisma_migrations'
            AND table_name != 'session'
            ORDER BY table_name;
        """)

        tables = cursor.fetchall()

        print(f"Total Tables: {len(tables)}")

        total_records = 0

        print(f"\n{'Table Name':<25} {'Records':>10}")
        print("-" * 36)

        for table in tables:
            table_name = table[0]

            query = sql.SQL("SELECT COUNT(*) FROM {};").format(
                sql.Identifier(table_name)
            )

            cursor.execute(query)
            record_count = cursor.fetchone()[0]

            print(f"{table_name:<25} {record_count:>10}")
            total_records += record_count

        print("-" * 36)
        print(f"Total Records: {total_records}")


def handle_choice(selected_option):
    if selected_option == "1":
        print("Listing database tables...")
        list_tables()

    elif selected_option == "2":
        print("Viewing records from a table...")
        view_records()

    elif selected_option == "3":
        print("Searching records...")
        search_records()

    elif selected_option == "4":
        view_database_statistics()

    elif selected_option == "5":
        print("Exiting...")
        return False

    elif selected_option == "6":
        display_about()

    else:
        print("Invalid option. Please select a valid option (1-6).")

    return True


def main():

    display_name()

    running = True

    while running:
        display_menu()
        selected_option = input("Select an option (1-6): ")

        try:
            running = handle_choice(selected_option)

        except psycopg.OperationalError:
            print("\nERROR: Unable to connect to PostgreSQL.")
            print("Check your database connection and Docker container.")
            print("Returning to main menu...\n")


if __name__ == "__main__":
    main()


from ticket_processor import process_ticket
from ai_client import generate_support_response
from database import insert_db,get_all_tickets

def run_support_system():

    print("\n===== NOVACART AI SUPPORT SYSTEM =====")

    ticket = input("\nEnter customer complaint: ")

    # Step 1: Process customer ticket
    processed_data = process_ticket(ticket)

    processed_ticket = processed_data["processed_ticket"]

    print("\nProcessed Ticket:")
    print(processed_ticket)

    # Step 2: Save ticket in SQLite
    insert_db(processed_ticket)


    # Step 3: Generate AI response using Gemini
    print("\nGenerating AI response...")

    ai_response = generate_support_response(processed_ticket)

    print("\n===== AI GENERATED RESPONSE =====")
    print(ai_response)

    # Step 4: Get all tickets
    print("\n===== ALL SAVED TICKETS =====")

    tickets = get_all_tickets()
    for ticket in tickets:
        print(ticket)


if __name__ == "__main__":
    run_support_system()

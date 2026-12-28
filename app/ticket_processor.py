def ticket_process(ticket):

    if not isinstance(ticket, str):
        return ""

    cleaned_ticket = ticket.strip().lower()
    return cleaned_ticket


def process_ticket(ticket):

    cleaned_ticket = ticket_process(ticket)
    result = {
        "original_ticket": ticket,
        "processed_ticket": cleaned_ticket,
        "status": "processed"
    }
    return result


def processed_multiple_tickets(tickets):

    processed_tickets = []

    for ticket in tickets:

        result = process_ticket(ticket)

        processed_tickets.append(result)

    return processed_tickets


def analyze_ticket():

    ticket = input("Enter Your Ticket :")

    processed_ticket = ticket_process(ticket)
    print(processed_ticket)

    result = {
        "ticket": processed_ticket,
        "length": len(processed_ticket)
    }

    return result


if __name__ == "__main__":
    ticket = "  My Order Has Not Been Delivered"
    result = process_ticket(ticket)
    print(result)

    tickets = [
        " Order not delivered ",
        " Product is damaged ",
        " Refund not received ",
        " Payment failed "
    ]

    results = processed_multiple_tickets(tickets)

    for result in results:
        print(result)

    analyzed_result = analyze_ticket()
    print(analyzed_result)

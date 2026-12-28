import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model =  os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    raise ValueError("GEMINI KEY is missing in .env file")


client =  genai.Client(api_key=api_key)

def generate_support_response(ticket):

    instructions = """
        You are a professional customer support assistant.
        
        
        Resposibilities:
        
        1- Understand Customer Complaints.
        2- Generate Polite and proffesional Response.
        3. Never invent order or refund status.
        4. Ask for missing information when necessary.
        """
    response = client.models.generate_content(
        model=model,
        contents=f"""
        Instructions:
        {instructions}

        Customer Ticket:
        {ticket}
        """
    )

    return response.text


if __name__ == "__main__":

    ticket = "My order has not been delivered even after 7 days."

    result = generate_support_response(ticket)

    print("\nGemini Generated Response:\n")
    print(result)

    
    

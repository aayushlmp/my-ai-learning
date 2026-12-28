from ncta_pdf_rag_app.output_generation import initialize_chat_session

def main() -> None:
    while True:
        user_input = input("Enter your search query: ");
        if user_input == 'exit':
            break;

        result = initialize_chat_session(user_input)
        print(result)


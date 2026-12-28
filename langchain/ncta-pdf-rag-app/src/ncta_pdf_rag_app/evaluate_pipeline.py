from datasets import Dataset
from ragas import evaluate
from ncta_pdf_rag_app.document_augumentation import get_retrieved_context
from ncta_pdf_rag_app.output_generation import initialize_chat_session
from ragas.metrics import Faithfulness, AnswerRelevance, ContextPrecision

faithfulness = Faithfulness()
answer_relevance = AnswerRelevance()
context_precision = ContextPrecision()

def evaluate_pipeline(test_questions: list[str]):
    answers = []
    contexts = []
    print("test_questions", test_questions)
    for q in test_questions:
        # Retrieve context raw objects
        raw_context = get_retrieved_context(q)
        formatted_context = [
            doc.page_content if hasattr(doc, "page_content") else str(doc) 
            for doc in (raw_context if isinstance(raw_context, list) else [raw_context])
        ]
        
        # Run inference
        ans = initialize_chat_session(q)
        
        answers.append(ans)
        contexts.append(formatted_context)

    # Build evaluation dataset
    eval_dataset = Dataset.from_dict({
        "question": test_questions,
        "answer": answers,
        "contexts": contexts
    })

    # Run automated LLM-as-a-Judge evaluation
    scores = evaluate(
        dataset=eval_dataset,
        metrics=[faithfulness, answer_relevance, context_precision]
    )
    return scores

questions = ["What is NTCA?", "How many tigers in Uttar Pradesh?", "Who was the Kailash Shankhla?"];
evaluate_results = evaluate_pipeline(questions);
print(evaluate_results)
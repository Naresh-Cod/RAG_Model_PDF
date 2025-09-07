from ..utils.rag_qa_engine import retrieve, generate_answer

def query_cli(index_path: str, k: int, question: str):
    contexts = retrieve(index_path, question, k=k)
    answer = generate_answer(question, contexts)
    print(answer)

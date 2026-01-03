# app/agents/document_agent.py

def answer_from_document(question, document_text):
    """
    Simple demo logic: if question contains 'leave policy', return a fake answer
    """
    if "leave policy" in question.lower():
        return "Leave policy: 12 days annual leave per year."
    return "Answer not found in document. Try Google."

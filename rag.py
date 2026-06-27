from utils.prompt import prompt
from utils.llm import load_llm

llm = load_llm()


def generate_answer(question, docs):
    """
    Generate an answer using the retrieved documents.
    """

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    return response.content
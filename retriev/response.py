from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langfuse.langchain import CallbackHandler
from config import settings
from retriev.prompt import medical_prompt


def format_docs(docs):

    formatted = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        formatted.append(
            f"""
Source: {source}
Page: {page}

Content:
{doc.page_content}
"""
        )

    return "\n\n".join(formatted)


def generate_response(question, docs):

    context = format_docs(docs)

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=settings.groq_api_key,
        temperature=0
    )

    chain = medical_prompt | llm | StrOutputParser()
    

    langfuse_handler = CallbackHandler()
    response = chain.invoke({
        "context": context,
        "question": question
    }, callbacks=[langfuse_handler])

    return response
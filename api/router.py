from fastapi import APIRouter, HTTPException, Request
from langfuse import observe
from api.model import QuestionRequest, AnswerResponse
from retriev.chain import medical_rag_chain

router = APIRouter()


@router.post("/ask", response_model=AnswerResponse)
@observe(name="medical-rag-api")
async def ask_question(request: Request, question: QuestionRequest):

    try:

        retriever = request.app.state.retriever

        response = medical_rag_chain(
            question.question,
            retriever
        )

        return AnswerResponse(
            question=question.question,
            answer=response["answer"],
            sources=response["sources"]
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
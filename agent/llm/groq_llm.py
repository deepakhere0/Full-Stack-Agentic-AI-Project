from langchain_groq import ChatGroq
from dotenv import load_dotenv
from agent.logger.logger import get_logger
from agent.exceptions.custom_exception import CustomException

load_dotenv()
logger = get_logger(__name__)


def get_groq_llm():
    try:
        logger.info("Groq LLM invoked")

        model = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0
        )

        return model
    except Exception as e:
        logger.error("Groq LLM failed", exc_info=True)
        raise CustomException(e)

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from config.settings import settings
from prompts.reviewer_prompt import REVIEWER_PROMPT


class ReviewerAgent:

    def __init__(self):
        self.llm = ChatOpenAI(
            model=settings.MODEL_NAME,
            temperature=0
        )

    def run(self, state):

        draft = state["draft_answer"]

        prompt = ChatPromptTemplate.from_template(
            REVIEWER_PROMPT
        )

        chain = prompt | self.llm

        response = chain.invoke({
            "draft_answer": draft
        })

        return {
            "review_feedback": response.content,
            "final_answer": response.content
        }
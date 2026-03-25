from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from config.settings import settings
from prompts.researcher_prompt import RESEARCHER_PROMPT
from tools.tavily_search import TavilySearchTool


class ResearcherAgent:

    def __init__(self):
        self.llm = ChatOpenAI(
            model=settings.MODEL_NAME,
            temperature=0.2
        )
        self.search_tool = TavilySearchTool()

    def run(self, state):

        query = state["query"]

        search_results = self.search_tool.search(query)

        context = "\n".join(search_results)

        prompt = ChatPromptTemplate.from_template(
            RESEARCHER_PROMPT + "\n\nContext:\n{context}"
        )

        chain = prompt | self.llm

        response = chain.invoke({
            "query": query,
            "context": context
        })

        return {
            "research_notes": [response.content],
            "draft_answer": response.content
        }
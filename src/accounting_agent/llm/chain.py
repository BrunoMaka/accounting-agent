import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(
    model="gpt-6-luna",
    api_key=api_key,
    max_tokens=300,
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um contador."),
    ("human", "Classifique: {descricao}"),
])
chain = prompt | llm
resposta = chain.invoke({"descricao": "papel e toner, R$ 480"})
print(resposta.content)

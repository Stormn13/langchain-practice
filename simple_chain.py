from model import local_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = PromptTemplate(
    template = 'generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="generate a five point summary from the following text {text}",
    input_variables=['text']
)

parser = StrOutputParser()

chain = prompt | local_model | parser | prompt2 | local_model | parser #type: ignore

result = chain.invoke({'topic': 'football'})
print(result)

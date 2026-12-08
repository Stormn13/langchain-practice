from langchain_huggingface import HuggingFacePipeline , ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import  BaseModel, Field
llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-3B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 256,
        "temperature": 0.7,
        "do_sample": True,
        "return_full_text": False,  # Ensures the output doesn't repeat your prompt
    },
    # device=0 uses your first GPU; use device=-1 (or omit) for CPU
    device=0,
)

chat_model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name: str = Field(description="name of the person")
    age: int = Field(description="Age of the person")
    city: str = Field(description="name of the city the person belongs to")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="generate the name, age and city of a fictional {place} person. \n {format_instructions}",
    input_variables=['place'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)


chain = template | chat_model | parser

result = chain.invoke({'place':'china'})
print(result)
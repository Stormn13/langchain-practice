from langchain_huggingface import HuggingFacePipeline , ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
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

parser = JsonOutputParser()

template = PromptTemplate(
    template='give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction' : parser.get_format_instructions()}
)

prompt = template.format()

result = chat_model.invoke(prompt)

final = parser.parse(result.content)

print(final)
from langchain_huggingface import HuggingFacePipeline , ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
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

#1st prompt -> detailed report

template1 = PromptTemplate(
    template='write a detailed report on {topic}',
    input_variables=['topic']
)

#2nd prompt -> summary


template2 = PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)


parser = StrOutputParser()

chain = template1 | chat_model | parser | template2 | chat_model | parser #type: ignore

chain.invoke({'topic': 'black hole'})
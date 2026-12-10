import uvicorn
from fastapi import FastAPI, HTTPException, Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM

import os
from dotenv import load_dotenv
load_dotenv()

app=FastAPI()

# LangSmith tracing is optional
if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGSMITH_API_KEY"]=os.environ["LANGCHAIN_API_KEY"]

SUPPORTED_LANGUAGES={"hindi","french"}

## API's

@app.post("/blogs")
async def create_blogs(request:Request):
    
    data=await request.json()
    topic= data.get("topic","")
    language = data.get("language", "").lower()

    if not topic:
        raise HTTPException(status_code=422,detail="'topic' is required")
    if language and language not in SUPPORTED_LANGUAGES:
        raise HTTPException(status_code=422,detail=f"'language' must be one of {sorted(SUPPORTED_LANGUAGES)}")

    ## get the llm object

    groqllm=GroqLLM()
    llm=groqllm.get_llm()

    ## get the graph
    graph_builder=GraphBuilder(llm)
    if language:
        graph=graph_builder.setup_graph(usecase="language")
        state=graph.invoke({"topic":topic,"current_language":language})

    else:
        graph=graph_builder.setup_graph(usecase="topic")
        state=graph.invoke({"topic":topic})
    

    return {"data":state}

if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)


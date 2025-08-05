from langchain.chains.question_answering import load_qa_chain
from langchain.llms import OpenAI

def answer_question(db, query):
    docs = db.similarity_search(query)
    llm = OpenAI(temperature=0)
    chain = load_qa_chain(llm, chain_type="stuff")
    result = chain.run(input_documents=docs, question=query)
    return result
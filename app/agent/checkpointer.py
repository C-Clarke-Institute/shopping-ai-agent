from langgraph.checkpoint.postgres import PostgresSaver

from app.core.config import settings

checkpointer_context = PostgresSaver.from_conn_string(settings.database_url)

def initiate_checkpointer():

    checkpointer = checkpointer_context.__enter__()

    checkpointer.setup()

    return checkpointer

def close_checkpointer() :

    checkpointer_context.__exit__(None,None,None)


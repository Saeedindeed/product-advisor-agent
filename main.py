import sqlite3
import os
from langgraph.checkpoint.sqlite import SqliteSaver
from graph import create_graph


checkpoint_db_path = os.getenv(
    "CHECKPOINT_DB_PATH",
    "checkpoints.sqlite"
)

connection = sqlite3.connect(
    checkpoint_db_path,
    check_same_thread=False
)

checkpointer = SqliteSaver(connection)
checkpointer.setup()

state_graph = create_graph()
graph = state_graph.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    pass
import os

# Turn LangSmith tracking ON
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = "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"   # <-- paste your key
os.environ["LANGSMITH_PROJECT"] = "tracingVectorsearch"         # runs are grouped under this name
os.environ["OPENAI_API_KEY"] = "sk-proj-myopenaikey" # <-- paste your key

print("LangSmith is connected!")

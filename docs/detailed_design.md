# Detailed design
## Module design
In this section we will discuss the design of the modules in the project.

![modules.png](img/modules.png)

### Modules
- `agent`: orchestrate all prompts, generators and tools to finish one task
- `prompt`: centralize all prompts
- `generator`: centralize all generators, such as `java_code_generator`, `python_code_genrator`, `sql_generator`, etc.
- `tool`: centralize all tools, such as `java_tools`, etc.
- `document_store`: manage all vector databases, such as `faiss`, `milvus`, etc.
- `memory`: manage llm memory, including short term memory and long term memory
- `config`: manage all configurations in one file
- `providers`: manage all llm providers, such as `openai`, `claude`, `llama` etc.


## Model design
TODO


## Prompt
TODO
## Memory
TODO
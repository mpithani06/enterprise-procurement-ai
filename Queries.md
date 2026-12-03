**What is LangGraph?**
L*angGraph is a framework for building stateful AI workflows and agents. It allows us to define different operations as nodes, connect them using edges, and maintain shared state throughout the workflow. It is useful when we need more control over execution, conditional routing, persistence and human approval


**What is the difference between LangChain and LangGraph?**  
LangChain provides components and abstractions for building LLM applications, while LangGraph provides explicit workflow orchestration, state management, branching, persistence and human-in-the-loop capabilities.
In this procurement application, we can have separate nodes for receiving purchase requests, validating them and preparing summaries.

**What are nodes, edges and state in LangGraph?**
nodes are the individual operations or python functions we use in the workflow
edges are the connections between the nodes and tells how the execution flow works
state represents the shared data/information maintained throughout the workflow

**Why use LangGraph instead of ordinary Python functions?**
Ordinary Python functions are sufficient for simple sequential operations. However, when an application requires conditional execution, loops, shared state, persistence, human approval and multiple agents, LangGraph provides a structured way to orchestrate and manage those workflows.

**Why do we need a shared State in LangGraph instead of simply passing the output of one Python function directly to another?**
In ordinary Python, we can pass the output of one function directly to another.
EX: request = receive_request()
      validate_request(request)
This works perfectly for simple sequential operations.
But consider our procurement application. As the workflow grows, we need to maintain several pieces of information:
- Original purchase request
- Request status
- Product specifications
- Budget
- Vendor details
- Vendor quotations
- Validation results
- Approval status
- Passing individual outputs between many functions becomes increasingly difficult to manage.
Instead, LangGraph maintains a shared state containing the information required by the workflow.It also supports features such as conditional routing, checkpointing and resuming execution, making complex workflows easier to manage.

**What is State in LangGraph?**
State is the shared data structure that maintains information throughout graph execution. Nodes read information from the state and return updates that LangGraph applies.

**What is TypedDict?**
TypedDict is a Python typing feature used to define the expected keys and value types of a dictionary. In LangGraph, we commonly use it to define the graph's state schema.

**Does every node need to return the entire state?**
No. A node can return only the fields it wants to update. LangGraph applies the partial update while preserving other state fields, subject to the configured reducers.

**What happens when a node updates an existing state field?**
By default, the new value replaces the previous value for that field.

**What is a node in LangGraph?**
A node is an individual operation in a LangGraph workflow. It can be a Python function that receives the current state, performs some operation and returns updates to the state. For example, in our procurement application, we have separate nodes for extracting purchase requirements, validating them and calculating the total budget.

**Can a LangGraph node call an external API?**
Yes. A node can call:
- REST APIs
- Databases
- External services
- LLMs
- Other Python functions
For example, our vendor discovery node can call a vendor management API to retrieve available vendors.

**Can a node be asynchronous?**
Yes. LangGraph supports asynchronous nodes using Python's async def and await.
They are useful when a workflow needs to perform asynchronous operations such as API requests, database queries or other I/O operations.

**Does every node need to return a dictionary?**
For the normal state-update pattern we're using, nodes return a dictionary containing state updates. LangGraph also supports other control-flow patterns, such as returning a Command to combine state updates with routing instructions.

**What happens if a node encounters an exception?**
The exception can propagate and fail graph execution unless we handle it or configure an appropriate retry policy. We should distinguish retryable technical failures from business validation failures.

**What happens when a node returns a partial state update?**
LangGraph applies the update and preserves other fields according to their reducers
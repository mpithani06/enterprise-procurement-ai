 **What is LangGraph?**
LangGraph is a framework for building stateful AI workflows and agents. It allows us to define different operations as nodes, connect them using edges, and maintain shared state throughout the workflow. It is useful when we need more control over execution, conditional routing, persistence and human approval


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

**what is parallel execution?**
Parallel execution means running multiple independent nodes from the same point in a graph.
This is useful when:
- Multiple API calls can be made independently.
- Different agents need to analyze the same input.
- Multiple documents need independent processing.
- Different validation checks don't depend on one another.

**How does LangGraph execute parallel nodes?**
LangGraph uses a Pregel-inspired execution model. It organizes execution into supersteps.
understand this simplified flow:
- A node completes and updates the state.
- LangGraph determines which nodes are ready to run.
- Independent nodes can execute in the same superstep.
- Their updates are applied to the shared state.
- The graph continues when the required work is complete.

**What are reducers in LangGraph?**
Suppose all three parallel nodes want to update the same state field called check_results.
For example:
- Budget node returns ["Budget is within limit"].
- Specification node returns ["Specifications met"].
- Quantity node returns ["Quantity is within limit"].- 
  
How should LangGraph combine these updates?
This is where reducers come in.
A reducer defines how multiple updates to a state field should be combined.
Without a reducer
If multiple parallel nodes update the same state field, LangGraph generally cannot decide how to combine those updates and can raise an InvalidUpdateError.
With a reducer
We can define a reducer to append the results to a list.

Annotated allows us to attach additional information to a field.
operator.add combines the lists by concatenating them.

Situation	                                                                        Reducer needed?
Different parallel nodes update different state fields	No
Multiple parallel nodes update the same state field	Yes, when their updates need to be combined
Reducers are especially useful when collecting results from multiple agents, parallel document processing, or multiple independent API calls.

**What is a loop in LangGraph?**
A loop (also called a cycle) happens when a node connects back to an earlier node.
A normal edge moves execution forward.
A cyclic edge sends execution back to an earlier node.

**How do we create a loop?**
Let's first understand the basic syntax.
    builder.add_edge("validate_request", "request_clarification")
    builder.add_edge("request_clarification", "validate_request")
The second edge connects back to the validation node.
However, this alone is not enough for a useful workflow. We need a condition to decide whether to repeat or exit.
That's where add_conditional_edges() comes in.

**Difference between sequential and cyclic workflows**
In a sequential workflow, nodes execute one after another in a predefined order. In a cyclic workflow, execution can return to a previously executed node based on a condition. This is useful when we need to retry an operation, correct invalid input, or improve an intermediate result before continuing.

**How does add_conditional_edges() control a loop?**
add_conditional_edges() uses a routing function to evaluate the current state and decide which node should execute next. Based on its return value, the workflow can continue, take another path, or loop back to an earlier node.

**Why do we need a maximum retry count?**
A maximum retry count prevents infinite loops. If an operation repeatedly fails or the input remains invalid, the workflow should stop retrying after a defined number of attempts and return an appropriate response or error.

**Why connect apply_correction back to validate_request?**
After applying a correction, we need to validate the updated state again. We should continue to the next procurement steps only when the corrected request passes validation.

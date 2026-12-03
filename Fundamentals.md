**What is LangGraph?**

LangGraph is a framework for building, controlling and managing stateful, multi-step AI applications and agents.
Imagine you want to build an AI application that handles customer support cases.
It needs to:
1. Receive a customer complaint.
2. Understand what the customer is asking.
3. Identify the issue category.
4. Search the relevant documentation.
5. Prepare a response.
6. Decide whether human approval is required.st, what happens next, what information is shared between functions, and what happens when a decision needs to be made?
That's where LangGraph comes in.
We can implement each operation as a separate function.

**Understand the graph concept**

Think of LangGraph as a flowchart where:
- Nodes: Individual operations or functions.
- Edges: Connections that determine the execution flow.Edges define how execution moves between nodes.
- State: Shared information that moves through the workflow.

-Remember these three definitions for interviews:
- Node = What operation should be performed?
- Edge = What should execute next?
- State = What information is maintained and shared?

Step 1: Install LangGraph
pip install -U langgraph
Add it to requirements.txt:
langgraph

from typing import TypedDict

TypedDict allows us to define the expected structure and types of our state dictionary.
TypedDict provides type information for static type checking and developer tooling. It does not automatically perform runtime validation of dictionary values.

The function accesses information from the shared state.  
Ex: def validate_request(state):

It returns only the field it wants to update:  
return {
    "validation_status": "Valid"
}
It does not need to return the entire state.
LangGraph applies this update to the existing state.

Method	        Explanation
StateGraph()	Creates a graph using the defined state schema
add_node()	Registers a Python function as a node
add_edge()	Connects two nodes
compile()	        Builds the executable graph
registering nodes does not automatically establish their execution order. We establish that using edges.

START represents the beginning.
END represents the completion.
The arrows represent edges.

**State schema vs Initial State vs Node Updates**
These three terms are often confused-
Term	        Meaning	                                                                        Example
State schema	Defines the expected state structure	                        ProcurementState
Initial state	Information provided when graph execution starts	initial_state
Node update	New or modified information returned by a node	        {"budget": 35000}
Think of it this way:
- Schema = Structure
- Initial state = Starting information
- Node update = Changes during execution
This distinction is very important.

A node doesn't independently decide the complete workflow execution sequence. Edges determine what happens next.

**Error handling inside Nodes**
Our vendor discovery node calls an external Vendor Management API.
What happens if:
- The API is unavailable?
- The API request times out?
- The vendor service returns invalid data?
We shouldn't allow an unhandled error to crash our application without a controlled response.
we have to handle this using exception handling inside a node
Not every error should be handled by returning a failure status.

Error	                                Typical handling
Invalid purchase quantity	Business validation; don't retry blindly
API timeout	                        Potentially retry
HTTP 429                            	Retry with backoff, respecting rate-limit instructions
HTTP 401	                                Fix authentication; don't repeatedly retry unchanged credentials
HTTP 500	                                Potentially retry with limits
Invalid API response	        Validate and handle as a data error

Normal edges
A normal edge connects one node to another and always follows that connection after the current node completes.
doesn't check whether validation/anything passed or failed.

Conditional edges
A conditional edge decides which node should execute next based on a condition.
How conditional edges work
LangGraph provides add_conditional_edges().
It takes three important things:
1. The node after which we want to make a decision.
2. A routing function that checks the state and returns a route.
3. A mapping that connects the returned route to the next node.

The routing function checks the validation result and decides the next node. LangGraph then executes the selected path. It doesn't execute both branches.
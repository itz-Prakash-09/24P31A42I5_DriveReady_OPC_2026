# Day 6 - Workflows and LangGraph

## Overview
Learned how to build structured AI workflows using LangGraph and route customer messages to different specialized agents.

## Topics Covered

1. Workflows vs Agents
   - Fixed execution paths
   - Dynamic decision-making

2. Planning Techniques
   - Chain-of-Thought
   - ReAct
   - Plan-and-Execute

3. Router Using Python
   - Intent classification
   - If / Elif / Else
   - Structured output using Pydantic

4. LangGraph State
   - TypedDict
   - Shared state between nodes

5. Nodes and Edges
   - StateGraph
   - START and END
   - add_node()
   - add_edge()

6. Conditional Edges
   - Routing decisions
   - add_conditional_edges()

7. Graph Execution
   - compile()
   - invoke()
   - stream()
   - draw_mermaid_png()

8. Agents Inside Workflows
   - FAQ Agent
   - Order Agent
   - Workflow-based routing

## Practical Implementation

Built a Sweet Crumbs bakery router using LangGraph.

The workflow:
1. Receives a customer message.
2. Classifies the intent as order, FAQ, or other.
3. Routes the message to the appropriate node.
4. Invokes a specialized agent.
5. Returns the final response.

## Technologies Used
- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- Google Colab

## Key Learning
A workflow controls the overall execution path, while specialized AI agents handle tasks that require intelligent decision-making.

from graph.workflow import graph

result = graph.invoke(
    {
        "user_input": "I need an ecommerce website for selling electronics."
    }
)

print(result["response"])
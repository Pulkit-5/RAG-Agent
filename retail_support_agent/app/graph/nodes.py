
import json
import re

from app.rag.retriever import RetrievalService
from app.rag.policy_resolver import PolicyResolver
from app.llm.llm import llm

from app.database.customer_queries import get_customer_details
from app.database.order_queries import get_customer_orders

from app.graph.schemas import IntentResult

from app.tools.return_eligibility import check_return_eligibility
from app.tools.refund_calculator import calculate_refund


retriever = RetrievalService()
resolver = PolicyResolver()


def retrieve_node(state):
    documents = retriever.retrieve(
        query=state["question"],
        top_k=6
    )

    return {"retrieved_documents": documents}


def resolve_policy_node(state):
    result = resolver.resolve(
        documents=state["retrieved_documents"],
        as_of_date=state.get("as_of_date")
    )

    return {
        "resolved_documents": result["documents"],
        "status": result["status"]
    }


def generate_answer_node(state):
    documents = state.get("resolved_documents", [])
    customer = state.get("customer_details")
    orders = state.get("customer_orders", [])
    return_result = state.get("return_result")
    refund_result = state.get("refund_result")

    context = {
        "policies": [
            {
                "id": doc["metadata"]["doc_id"],
                "title": doc["metadata"]["title"],
                "content": doc["content"]
            }
            for doc in documents
        ],
        "customer": customer,
        "orders": orders,
        "return_eligibility": return_result,
        "refund_calculation": refund_result
    }

    prompt = f"""
You are a retail customer support agent.

Intent: {state["intent"]}

Use only the provided data.
Never invent customer or order information.
Never override deterministic tool results.
Do not reveal another customer's information.

For refund calculations:
- Treat gross_refund as the gross amount, not the final refund.
- Never assume fees are zero.
- Never claim that uncalculated fees have been deducted.
- State that the final refund is pending applicable deductions.

For return eligibility:
- Explain the deterministic eligibility result exactly.

Available data:
{json.dumps(context, ensure_ascii=False, default=str)}

User question:
{state["question"]}

Cite supporting policies using [SOURCE: DOCUMENT_ID].
Only cite relevant policies.
"""

    response = llm.invoke(prompt)
    answer = response.content

    cited_ids = set(
        re.findall(r"\[SOURCE:\s*([A-Z0-9-]+)\]", answer)
    )

    citations = []
    seen = set()

    for doc in documents:
        metadata = doc["metadata"]
        doc_id = metadata["doc_id"]

        if doc_id in cited_ids and doc_id not in seen:
            citations.append({
                "document": metadata["title"],
                "document_id": doc_id,
                "version": metadata["version"],
                "effective_from": metadata["effective_from"]
            })
            seen.add(doc_id)

            answer = re.sub(
                rf"\[SOURCE:\s*{re.escape(doc_id)}\]",
                metadata["title"],
                answer
            )

    # Enforce refund clarification outside the LLM.
    if refund_result and "error" not in refund_result:
        answer += (
            "\n\nImportant: The calculated amount is a gross refund. "
            "Applicable restocking and reverse shipping fees have "
            "not been calculated. The final refund amount is "
            "therefore not yet confirmed."
        )

    return {
        "answer": answer.strip(),
        "status": (
            "calculated"
            if return_result is not None or refund_result is not None
            else "retrieved_fact"
        ),
        "citations": citations
    }


def fetch_customer_data_node(state):
    customer_id = state.get("customer_id")

    if not customer_id:
        return {
            "customer_details": None,
            "customer_orders": []
        }

    return {
        "customer_details": get_customer_details(customer_id),
        "customer_orders": get_customer_orders(customer_id)
    }


def classify_intent_node(state):
    classifier = llm.with_structured_output(IntentResult)

    result = classifier.invoke(
        f"""
Classify the user's request into exactly one category:

policy: General questions about store policies.
order: Questions about order status or order details.
return: Questions about return eligibility or initiating a return.
refund: Questions about calculating or estimating a refund amount.
warranty: Questions about product warranty.
general: Greetings or unrelated questions.

Important:
A refund calculation request must be classified as refund,
not return.

User request: {state["question"]}
"""
    )

    return {"intent": result.intent}


def return_eligibility_node(state):
    result = check_return_eligibility(
        customer_id=state["customer_id"],
        order_id=state["order_id"],
        sku=state["sku"],
        requested_on=state["as_of_date"]
    )

    return {"return_result": result}


def refund_calculation_node(state):
    result = calculate_refund(
        customer_id=state["customer_id"],
        order_id=state["order_id"],
        sku=state["sku"],
        quantity=state["quantity"],
        as_of_date=state["as_of_date"]
    )

    return {"refund_result": result}

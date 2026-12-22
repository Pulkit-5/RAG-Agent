import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Retail AI Support",
    page_icon="🛍️",
    layout="centered",
)
st.title("Retail AI Support Agent")
st.caption("AI-powered customer assistance")

customer_id = st.text_input("Customer ID", value="C1001")
order_id = st.text_input("Order ID (for returns/refunds)", value="")
sku = st.text_input("SKU (for returns/refunds)", value="")
quantity = st.number_input("Quantity (for refunds)", min_value=0, value=0, step=1)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask about orders, returns or refunds...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    payload = {
        "question": question,
        "as_of_date": "2026-12-21",
        "order_id": order_id or None,
        "sku": sku or None,
        "quantity": quantity or None,
    }
    headers = {"X-Customer-Id": customer_id}

    try:
        response = requests.post(f"{API_URL}/ask", json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        answer = data.get("answer", "")
        status = data.get("status", "")
        trace_id = data.get("trace_id", "")
    except Exception as exc:
        answer = f"Error: {exc}"
        status = "error"
        trace_id = ""

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    with st.chat_message("assistant"):
        st.write(answer)
        if status:
            st.caption(f"Status: {status}")
        if trace_id:
            st.caption(f"Trace ID: {trace_id}")

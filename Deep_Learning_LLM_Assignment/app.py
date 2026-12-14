import streamlit as st
from pydantic import BaseModel, Field, ValidationError
from typing import Literal

class Ticket(BaseModel):
    category: Literal["billing", "delivery", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(min_length=1)

st.title("Customer Support Response Validator")
st.write("Paste an AI-generated response to check whether it follows the required format.")

response = st.text_area("Paste response here:")

if st.button("Validate Response"):
    if not response.strip():
        st.warning("Please paste a response first.")
    else:
        try:
            ticket = Ticket.model_validate_json(response)

            st.success("Valid response!")

            st.subheader("Extracted Fields")
            st.write("**Category:**", ticket.category)
            st.write("**Priority:**", ticket.priority)
            st.write("**Summary:**", ticket.summary)

        except ValidationError:
            st.error(
                "Invalid response. Please provide valid JSON with "
                "category, priority, and summary fields."
            )
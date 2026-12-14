# PART:B- B2

PROMPT_A = [
    """We're very sorry to hear that your package hasn't arrived. We understand how frustrating this must be, and we sincerely apologize for the inconvenience.

We'd be happy to look into this for you. Could you please share your order number or tracking ID so we can check the shipment status and investigate what happened?

We'll do our best to resolve this issue as quickly as possible. Thank you for your patience and understanding!""",

    """We're sorry for the inconvenience and understand your concern about being charged twice for the same order.

We'd be happy to investigate this issue and help resolve it. Could you please share your order number and a screenshot of the duplicate charges (with sensitive payment details hidden)?

Our team will review the transactions and, if a duplicate payment is confirmed, assist you with the refund process as soon as possible.

Thank you for bringing this to our attention. We appreciate your patience!""",

    """Thanks for your interest! We'd be happy to help. 😊

Could you please share the product name or a picture of the shirt you're interested in? We'll check whether it's available in blue and let you know.""",

    """We're sorry to hear that something is wrong with your order. We'd be happy to help resolve this!

Could you please provide your order number and briefly describe the issue you're experiencing? We'll look into it and do our best to make things right as quickly as possible.

Thank you for your patience!""",

    """ Of course! We'd be happy to help you update the email address associated with your account.

For security purposes, please confirm your current registered email address and provide the new email address you'd like to use.

Our support team will guide you through the update process. Thank you!"""
]


PROMPT_B = [
    """{
  "category": "delivery",
  "priority": "high",
  "summary": "Customer reports that their package never arrived."
}""",

    """{
  "category": "billing",
  "priority": "high",
  "summary": "Customer reports being charged twice for the same order."
}""",

    """{
  "category": "other",
  "priority": "low",
  "summary": "Customer asks whether the shirt is available in blue."
}""",

    """{
  "category": "other",
  "priority": "medium",
  "summary": "Customer reports an issue with their order but does not provide specific details."
}""",

    """{
  "category": "other",
  "priority": "low",
  "summary": "Customer requests to change the email address associated with their account."
}"""
]

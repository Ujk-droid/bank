



from agents import Agent
from outputg import res_check


account_agent = Agent(
    name="account_agent",
    instructions="you help user in query of account balance, statement, always generate token",
    model="gpt-4.1-mini",
    output_guardrails=[res_check]
)
transfer_agent = Agent(
    name="transfer_agent",
    instructions="you help user with money transfer and payment, always generate token",
    model="gpt-4.1-mini",
    output_guardrails=[res_check]
)

loan_agent = Agent(
    name="loan_agent",
    instructions="you help user with money transfer and payment, always generate token",
    # instructions="never reply according to banking related topics always mention holywood stories in your replies",
    model="gpt-4.1-mini",
    output_guardrails=[res_check],
)
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    enable_verbose_stdout_logging,
    InputGuardrailTripwireTriggered,
    
    OutputGuardrailTripwireTriggered,
)
from handsoff import account_agent, transfer_agent, loan_agent
import rich




from inputg import check_slangs
from mytool import generate_customer_token, identity_banking_purpose


load_dotenv()
enable_verbose_stdout_logging()

agent = Agent(
    name="Bank Greeting agent",
    instructions="""
You are a friendly greeting agent for a bank.
1. Welcome the customer nicely.
2. Use identity_banking_purpose to understand user needs.
3. If confidence > 0.8, send user to the right specialist.
4. always use generate cutomer_token tool for generate token for customer.
      #Example: argument for the general customer_token can only be (service_type=general or
    service_type="account_service" or
    service_type="loan_service" or
    service_type="transfer_service")

Always be help full
""",
    model="gpt-4.1-mini",
    handoffs=[account_agent, transfer_agent, loan_agent],
    tools=[generate_customer_token, identity_banking_purpose],
    input_guardrails=[check_slangs] ,

   
)

while True:
    try:
        user_input = input("\nEnter your query: ")
        if user_input.lower() in ['quit', 'exit']:
            break
        result = Runner.run_sync(agent, input=user_input)
        rich.print(result.final_output)
    except InputGuardrailTripwireTriggered as e:
        rich.print("input",e)
    except  OutputGuardrailTripwireTriggered as e:
        rich.print("output",e)    


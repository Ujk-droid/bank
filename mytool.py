
import random
from agents import function_tool
from pydantic import BaseModel, Field


class serviceType(BaseModel):
    service:str
    confidance:float
    keywords_detected:list[str]
    reasioning:str


class ToolInfo(BaseModel):
    Token_number: str = Field(description="this takes token")
    wait_time: str = Field(description="this takes wait value")
    message: str = Field(description="this takes message")
    service_type: str = Field(description="this takes service_type value")
@function_tool
def identity_banking_purpose(customer_request:str):
    """it is a simple function to figure out what banking service customer needs"""
    request =customer_request.lower()
    if ("balance" in request) or ("account" in request) or ("statments" in request):
        return serviceType(
              service="account_service",
              confidance=0.9,
              keywords_detected=["balance","account","statments"],
              reasioning="customer want to check their account"
        )
    elif ("transfer" in request) or ("send" in request) or ("payment" in request):
        return serviceType(
              service="transfer_service",
              confidance=0.9,
              keywords_detected=["transfer","send","payment"],
               reasioning="customer want to transfer money or make payment",)
    elif ("loan" in request) or ("mortgage" in request) or ("borrow" in request):
        return serviceType(
              service="loan_service",
              confidance=0.9,
              keywords_detected=["loan","mortgage","borrow"],
              reasioning="customer needs help with loan")
    else:return serviceType(
              service="general_banking",
              confidance=0.5,
              keywords_detected=["general"],
              reasioning="customer need banking help")
    

@function_tool
def generate_customer_token(service_type: str = "general") -> ToolInfo:
    """generate a token for customer queue the value of service_type argument can be only these as mention below.
    Args:
    service_type="general",
    service_type="account_service",
    service_type="loan_service",
    service_type="transfer_service",
    """

    if service_type == "account_service":
        prefix = "A"
        wait_time = "5 to 10 minutes"
    elif service_type == "loan_service":
        prefix = "L"
        wait_time = "2.5 to 10 minutes"
    elif service_type == "transfer_service":
        prefix = "T"
        wait_time = "10 to 20 minutes"
    else:
        prefix = "G"
        wait_time = "8 to 10 minutes"

    Token_number = f"{prefix}{random.randint(100, 999)}"

    return ToolInfo(
        Token_number=Token_number,
        wait_time=wait_time,
        message=f"please take token {Token_number} and wait for {wait_time} and have a seat. We will call you shortly!",
        service_type=service_type
    )
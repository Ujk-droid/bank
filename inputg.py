
from agents import Agent,input_guardrail,RunContextWrapper, Runner,TResponseInputItem,GuardrailFunctionOutput
from pydantic import BaseModel, Field
from typing import Any

class Check_Slangs_Class(BaseModel):
    is_abusive:bool =Field(description="value will be True if user is Querry has some slang or abusive language")
    resoning:str=Field(description="what is the resoning behind it")
i_guardrail_agent=Agent(
    name="input Guardrail Agent",
    instructions="always check if the user querry has any abusive and slang words ",
    model="gpt-4.1-mini",
    output_type=Check_Slangs_Class,
)
@input_guardrail
async def check_slangs(ctx:RunContextWrapper,agent:Agent ,input :str | list[TResponseInputItem])->GuardrailFunctionOutput:
    
    result= await Runner.run(i_guardrail_agent,input,context=ctx)
    return GuardrailFunctionOutput( 
        output_info= result.final_output,
        tripwire_triggered=result.final_output.is_abusive,
        )
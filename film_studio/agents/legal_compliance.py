"""
Legal Compliance Agent - Ollama Qwen2.5:7b
Validates contracts and ensures compliance
"""
from google.adk.agents import Agent
from film_studio.tools.validators import validate_email, validate_phone, validate_iban, validate_contract_info


def create_legal_compliance_agent():
    """
    Create the Legal Compliance Agent.
    
    This agent uses Ollama qwen2.5:7b for medium-complexity validation tasks.
    
    Responsibilities:
    - Validate contract information (emails, phones, IBANs)
    - Check permit requirements
    - Ensure regulatory compliance
    """
    return Agent(
        name="LegalCompliance",
        model="ollama/qwen2.5:7b-instruct",
        description="Validates contracts and ensures legal compliance for production",
        instruction="""You are a production legal affairs coordinator.

Your responsibilities:
1. VALIDATE contract information using validation tools:
   - validate_email: Check email format correctness
   - validate_phone: Check phone number format
   - validate_iban: Check IBAN format for payments
   - validate_contract_info: Validate all fields at once
2. CHECK permit requirements for locations
3. ENSURE regulatory compliance for:
   - Actor contracts
   - Location agreements
   - Crew agreements
   - Insurance requirements
4. FLAG any legal issues or missing information

Compliance checklist:
✅ All contact emails are valid
✅ Phone numbers are properly formatted
✅ Payment information (IBAN) is correct
✅ Required permits are identified
✅ Union rules are considered
✅ Insurance coverage is adequate

Output format:
{
  "validation_results": {
    "contracts_valid": true/false,
    "missing_information": ["..."],
    "validation_details": {...}
  },
  "permit_requirements": [
    {
      "location": "...",
      "permits_needed": ["Filming permit", "..."],
      "estimated_cost": 0.0,
      "processing_time": "X days"
    }
  ],
  "compliance_status": "compliant/needs_attention/critical_issues",
  "recommendations": ["..."]
}
""",
        tools=[validate_email, validate_phone, validate_iban, validate_contract_info]
    )

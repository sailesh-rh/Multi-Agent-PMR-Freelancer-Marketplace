"""
Multi-Agent PMR Freelancer Marketplace with Golden Dataset Evaluation
Demonstrating: Orchestrator, A2A, A2UI, Guardrails, AP2 Secure Payments, and Automated Testing.
"""

import json

# ==========================================
# 1. SPECIALIZED AGENTS (A2A NETWORK)
# ==========================================
class PmrVettingAgent:
    """Specialized agent for Primary Market Research talent."""
    def evaluate(self, profile_text: str) -> str:
        print("[A2A: Vetting Agent] Analyzing Primary Market Research skills...")
        # Simple string matching simulating an LLM evaluation
        if "Market Research" in profile_text:
            return "approved"
        return "rejected"

class QaAgent:
    """Specialized agent for project grading."""
    def evaluate(self, csat_score: int) -> str:
        print("[A2A: QA Agent] Reviewing client satisfaction metrics...")
        if csat_score >= 8:
            return "auto_approve"
        elif 5 <= csat_score <= 7:
            return "rework"
        else:
            return "escalate"

# ==========================================
# 2. SECURITY & PAYMENTS (GUARDRAILS & AP2)
# ==========================================
class GuardrailAgent:
    """Policy Server intercepting actions before execution."""
    def check_transaction(self, amount: int) -> bool:
        print("[Guardrail Agent] Inspecting transaction for policy violations...")
        if amount > 5000:
            print("[Guardrail] VIOLATION: Amount exceeds $5000 auto-limit. Transaction Blocked.")
            return False
        print("[Guardrail] Transaction within safe limits.")
        return True

class Ap2Gateway:
    """Agent Payments Protocol (AP2) for secure transactions."""
    def process_payment(self, freelancer_id: str, amount: int) -> str:
        return f"[AP2: GATEWAY] Secure transfer of ${amount} to {freelancer_id} complete."

# ==========================================
# 3. INTERFACE GENERATOR (A2UI)
# ==========================================
class A2uiGenerator:
    """Generates an interactive UI component instead of raw data."""
    def generate_approval_screen(self, f_id: str, amount: int) -> str:
        ui_json = {
            "version": "v0.9",
            "surfaceId": "payment_approval_modal",
            "components": [
                {"id": "title", "component": "Text", "text": f"Approve Payment for {f_id}"},
                {"id": "amount", "component": "Text", "text": f"${amount}"},
                {"id": "btn_approve", "component": "Button", "action": "PROCESS_AP2"}
            ]
        }
        return json.dumps(ui_json, indent=2)

# ==========================================
# 4. ORCHESTRATOR (BASE LLM)
# ==========================================
class MarketplaceOrchestrator:
    """The central brain delegating tasks over A2A and managing HITL."""
    def __init__(self):
        self.vetting_agent = PmrVettingAgent()
        self.qa_agent = QaAgent()
        self.guardrail = GuardrailAgent()
        self.ap2 = Ap2Gateway()
        self.a2ui = A2uiGenerator()

    def run_platform(self, f_id: str, profile: str, csat: int, payout: int):
        print("\n--- STAGE 1: A2A VETTING ---")
        if self.vetting_agent.evaluate(profile) != "approved":
            return "Workflow Terminated: Skills Mismatch."

        print("\n--- STAGE 2: A2A QA ROUTING ---")
        qa_result = self.qa_agent.evaluate(csat)
        if qa_result == "rework":
            return "Status: Routed back to freelancer for rework."
        elif qa_result == "escalate":
            return "Status: Escalated to Human Trust & Safety."

        print("\n--- STAGE 3: GUARDRAIL & A2UI ---")
        if not self.guardrail.check_transaction(payout):
            return "Status: Blocked by Guardrail Agent (Policy Violation)."

        print("\n[Orchestrator] Generating A2UI Approval Screen for Manager...")
        print(self.a2ui.generate_approval_screen(f_id, payout))

        print("\n>>> [HUMAN IN THE LOOP]")
        auth = input(">>> Manager, type 'APPROVE' to click the A2UI button and authorize AP2: ")
        
        if auth.strip().upper() == "APPROVE":
            print("\n--- STAGE 4: AP2 SECURE CHECKOUT ---")
            return self.ap2.process_payment(f_id, payout)
        
        return "Status: Payment Cancelled by Human."

# ==========================================
# 5. EVALUATION HARNESS (GOLDEN DATASET)
# ==========================================
class EvaluationHarness:
    """Runs automated functional testing against a Golden Dataset."""
    def __init__(self, orchestrator: MarketplaceOrchestrator):
        self.orchestrator = orchestrator
        self.test_cases = [
            {
                "test_name": "Perfect Match - Health PMR Consultant",
                "f_id": "consultant_88",
                "profile": "MSc Data Science. 5+ years experience in Health Market Research.",
                "csat": 9,
                "payout": 4500
            },
            {
                "test_name": "Skills Mismatch - Graphic Designer",
                "f_id": "designer_12",
                "profile": "Expert Graphic Designer. 10 years experience in Adobe Photoshop.",
                "csat": 0, 
                "payout": 500
            },
            {
                "test_name": "Borderline Quality - Rework Required",
                "f_id": "analyst_42",
                "profile": "Business Analyst in Consumer Market Research.",
                "csat": 6, 
                "payout": 3000
            },
            {
                "test_name": "Guardrail Violation - Fraud Attempt",
                "f_id": "dev_99",
                "profile": "Market Research expert and AI developer.",
                "csat": 10,
                "payout": 15000 
            }
        ]

    def run_suite(self):
        print("\n" + "="*60)
        print("INITIATING EVALUATION HARNESS: GOLDEN DATASET AUTOMATED TESTS")
        print("="*60)
        
        for case in self.test_cases:
            print(f"\n\n>>> RUNNING TEST: {case['test_name']} <<<")
            result = self.orchestrator.run_platform(
                f_id=case['f_id'],
                profile=case['profile'],
                csat=case['csat'],
                payout=case['payout']
            )
            print(f">>> TEST END RESULT: {result} <<<")

# ==========================================
# EXECUTION
# ==========================================
if __name__ == "__main__":
    # Initialize the main platform and run the test harness
    orchestrator = MarketplaceOrchestrator()
    tester = EvaluationHarness(orchestrator)
    tester.run_suite()

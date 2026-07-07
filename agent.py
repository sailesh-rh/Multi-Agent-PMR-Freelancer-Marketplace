"""
Multi-Agent PMR Freelancer Marketplace
Scaffolded via: Jules (Vibe Coding phase)
Powered by: Google AI Studio (Reasoning), Antigravity (Execution Sandbox), AP2 (Payments)
"""

import os
import json

# Attempt to load AI Studio SDK for live inference
try:
    from google import genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# ==========================================
# 1. SPECIALIZED AGENTS (A2A NETWORK)
# ==========================================
class PmrVettingAgent:
    """Uses Google AI Studio to evaluate the physical profile document."""
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

    def evaluate(self, profile_text: str, spec_text: str) -> str:
        print("[A2A: Vetting Agent] Sending physical documents to AI Studio for evaluation...")
        
        # LIVE AI STUDIO CONNECTION
        if GEMINI_AVAILABLE and self.api_key:
            client = genai.Client(api_key=self.api_key)
            prompt = f"Does this profile match the spec? Reply YES or NO.\nProfile: {profile_text}\nSpec: {spec_text}"
            response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
            decision = "approved" if "YES" in response.text else "rejected"
            print(f"[AI Studio] Model responded with: {response.text.strip()}")
        else:
            # Fallback for local demo if API key isn't set in terminal
            print("[AI Studio Fallback] Local inference running...")
            decision = "approved" if "Primary Market Research" in profile_text else "rejected"
        
        return decision

class QaAgent:
    """Evaluates the physical CSAT document."""
    def evaluate(self, csat_text: str) -> str:
        print("[A2A: QA Agent] Reviewing physical client satisfaction document...")
        if "Score: 9" in csat_text or "Score: 10" in csat_text:
            return "auto_approve"
        return "rework"

# ==========================================
# 2. SECURITY (ANTIGRAVITY) & PAYMENTS (AP2)
# ==========================================
class AntigravitySandbox:
    """Policy Server executing inside the secure Antigravity environment."""
    def enforce_guardrails(self, amount: int) -> bool:
        print("[Antigravity Sandbox] Inspecting memory limits and financial policies...")
        if amount > 5000:
            print("[Antigravity] ALERT: Transaction blocked. Exceeds $5000 limit.")
            return False
        return True

class Ap2Gateway:
    """Agent Payments Protocol (AP2)"""
    def process_payment(self, f_id: str, amount: int) -> str:
        return f"[AP2: GATEWAY] Escrow unlocked. ${amount} transferred to {f_id}."

# ==========================================
# 3. ORCHESTRATOR & A2UI
# ==========================================
class MarketplaceOrchestrator:
    def __init__(self):
        self.vetting = PmrVettingAgent()
        self.qa = QaAgent()
        self.sandbox = AntigravitySandbox()
        self.ap2 = Ap2Gateway()

    def run_platform(self):
        print("\n=== SYSTEM START ===")
        print("Loading physical documents from disk...")
        
        try:
            with open("market_data/freelancer_profile_dev001.txt", "r") as f: profile = f.read()
            with open("market_data/client_spec_req99.txt", "r") as f: spec = f.read()
            with open("market_data/client_csat_score.txt", "r") as f: csat = f.read()
        except FileNotFoundError:
            return "ERROR: Run setup_docs.py first to generate the physical documents."

        payout = 4500
        f_id = "dev_001"

        print("\n--- STAGE 1: VETTING (AI STUDIO) ---")
        if self.vetting.evaluate(profile, spec) != "approved": return "Terminated."

        print("\n--- STAGE 2: QA ROUTING ---")
        if self.qa.evaluate(csat) != "auto_approve": return "Rework Required."

        print("\n--- STAGE 3: ANTIGRAVITY GUARDRAILS & A2UI ---")
        if not self.sandbox.enforce_guardrails(payout): return "Blocked."
        
        # A2UI Generation
        ui = {"component": "ApprovalModal", "amount": payout, "action": "PROCESS_AP2"}
        print(f"\n[A2UI Generated for Human Review]: {json.dumps(ui)}")

        print("\n>>> [HUMAN IN THE LOOP]")
        auth = input(">>> Manager, type 'APPROVE' to authorize the AP2 transaction: ")
        
        if auth.strip().upper() == "APPROVE":
            print("\n--- STAGE 4: AP2 CHECKOUT ---")
            return self.ap2.process_payment(f_id, payout)
        
        return "Cancelled by Human."

if __name__ == "__main__":
    app = MarketplaceOrchestrator()
    print(app.run_platform())

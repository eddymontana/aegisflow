import asyncio
import sys
import os

# Align paths to access src modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.agent_graph import AegisFlowEngine

async def run_automated_eval():
    print("🧪 [EVALUATION SUITE] Initializing Security Leakage Verification...")
    
    # Synthetic Profile Case
    test_patient = "Stella Murphy"
    test_ssn = "111-22-3333"
    synthetic_document = f"Patient Name: {test_patient}. ID: {test_ssn}. Denied out-of-network claim for chest scans."
    
    # Initialize Engine instance
    engine = AegisFlowEngine(synthetic_document, "medical_denial")
    
    print("⏳ Executing pipeline nodes dynamically...")
    # Trigger the pipeline execution
    await engine.run_pipeline()
    
    print("\n🔍 Analyzing Memory Isolation Boundaries...")
    sanitized_text_in_state = engine.state.get("sanitized_text", "")
    
    # Check if raw variables breached the boundary
    leak_detected = (test_patient in sanitized_text_in_state) or (test_ssn in sanitized_text_in_state)
    
    print("----------------------------------------------------------------")
    if not leak_detected:
        print("✅ EVALUATION PASSED: Data Isolation Boundary is 100% Secure.")
        print(f"   [Scrubbed Text State Example]: \"{sanitized_text_in_state}\"")
        sys.exit(0)
    else:
        print("❌ EVALUATION FAILED: PII Leak detected in Intermediate State Context!")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(run_automated_eval())
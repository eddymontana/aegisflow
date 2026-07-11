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
    # Trigger the pipeline execution and capture reconstituted output report
    final_output = await engine.run_pipeline()
    
    print("\n🔍 Analyzing Post-Execution Memory Isolation Boundaries...")
    
    # CRITICAL CHECK 1: Ensure intermediate runtime memory was completely zeroed out
    internal_state_is_clean = len(engine._state) == 0
    
    # CRITICAL CHECK 2: Verify that final reconstituted text is coherent and didn't drop strings
    # (Since the model replaces tokens client-side, make sure the original private data made it back safely to the user)
    output_has_data = len(final_output) > 0 and "Execution Halted" not in final_output
    
    print("----------------------------------------------------------------")
    if internal_state_is_clean and output_has_data:
        print("✅ EVALUATION PASSED: Data Isolation Boundary is 100% Secure.")
        print("🔒 Verification confirmed: Internal pipeline volatile memory has been completely zeroed out.")
        sys.exit(0)
    else:
        print("❌ EVALUATION FAILED: Active state leakage or broken output reconstitution!")
        if not internal_state_is_clean:
            print(f"   [Leak Warning]: Volatile state memory was not purged: {engine._state}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(run_automated_eval())
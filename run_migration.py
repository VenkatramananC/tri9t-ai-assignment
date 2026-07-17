import requests

BASE_URL = "http://127.0.0.1:8000"

def execute_pipeline():
    print("🚀 Initializing Self-Contained Pipeline Verification Sequences...")
    
    # 1. Ingest manual version 1
    print("\n📥 Ingesting Document Variant Version 1...")
    r1 = requests.post(f"{BASE_URL}/document/ingest", params={"file_path": "data/ct200_manual.pdf", "version": 1})
    print("V1 Ingestion Response Code:", r1.status_code)
    try:
        print("V1 Ingestion Response Payload:", r1.json())
    except:
        print("V1 Ingestion Response Text:", r1.text)
    
    # 2. Browse nodes to pick target tracking targets
    print("\n🔍 Fetching parsed elements from version 1 tree...")
    r2 = requests.get(f"{BASE_URL}/nodes/browse", params={"version": 1})
    nodes_v1 = r2.json()
    
    if not nodes_v1:
        print("❌ Error: No nodes returned for Version 1. Check server trace logs.")
        return

    # Target specific nodes safely from the parsed payload
    target_node_ids = [nodes_v1[0]['id'], nodes_v1[1]['id']]
    print(f"📌 Pinning dynamic selection over node elements: {target_node_ids}")
    
    # 3. Create version-pinned configuration choice
    r3 = requests.post(f"{BASE_URL}/selections", json={
        "name": "Safety Core Critical Featureset",
        "node_ids": target_node_ids,
        "version": 1
    })
    sel_data = r3.json()
    selection_id = sel_data["selection_id"]
    print("Selection Pinned Footprint ID:", selection_id)
    
    # 4. Fire structured production LLM generations
    print("\n🧠 Invoking Resilient LLM Prompt Engine...")
    r4 = requests.post(f"{BASE_URL}/generation/{selection_id}/generate-qa")
    print("Generated QA Ideas Output Payload Summary:", r4.json())
    
    # 5. Ingest manual version 2 containing specification transformations
    print("\n📥 Ingesting Document Variant Version 2 (Updating baseline metrics data)...")
    r5 = requests.post(f"{BASE_URL}/document/ingest", params={"file_path": "data/ct200_manual_v2.pdf", "version": 2})
    print("V2 Ingestion Response Code:", r5.status_code)
    try:
        print("V2 Ingestion Response Payload:", r5.json())
    except:
        print("V2 Ingestion Response Text:", r5.text)
    
    # 6. Evaluate runtime drift calculation alerts directly via Retrieval API
    print("\n🎯 Verifying Traceability Impact Analysis Alert Matrix...")
    r6 = requests.get(f"{BASE_URL}/generation/{selection_id}/status")
    print("Final Integrity Status Report Details:")
    print(r6.json())

if __name__ == "__main__":
    execute_pipeline()
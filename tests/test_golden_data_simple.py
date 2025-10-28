import json
import pytest

# Simple Golden Data Tests - without snapshot for now
# Generated from: Golden Data Set (9.26.2025).xlsx

@pytest.mark.asyncio
async def test_golden_data_transunion_question(client):
    """
    Golden Data Test: TransUnion subscriber code question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSCAR?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0
    
    # Print the response for manual verification
    print(f"\nQuestion: I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSCAR?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_operator_roles(client):
    """
    Golden Data Test: Operator roles question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "What roles should I assign to my operators?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0
    
    # Print the response for manual verification
    print(f"\nQuestion: What roles should I assign to my operators?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_skill_based_routing(client):
    """
    Golden Data Test: Skill-Based Routing question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "What is Skill-Based Routing?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0
    
    # Print the response for manual verification
    print(f"\nQuestion: What is Skill-Based Routing?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_consumer_disputes(client):
    """
    Golden Data Test: Consumer disputes (ACDVs) question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "How can I access consumer disputes (ACDVs) in e-OSCAR?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0
    
    # Print the response for manual verification
    print(f"\nQuestion: How can I access consumer disputes (ACDVs) in e-OSCAR?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_response_codes(client):
    """
    Golden Data Test: e-OSCAR Response Codes question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "What are the various e-OSCAR Response Codes?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0
    
    # Print the response for manual verification
    print(f"\nQuestion: What are the various e-OSCAR Response Codes?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")




import json
import pytest

# Complete Golden Data Tests with Snapshots and Validation
# Generated from: Golden Data Set (9.26.2025).xlsx

def validate_answer(response_content, expected_keywords):
    """Validate that response contains expected content"""
    if not expected_keywords:
        return True
    
    response_lower = response_content.lower()
    found_keywords = []
    
    for keyword in expected_keywords:
        if keyword.lower() in response_lower:
            found_keywords.append(keyword)
    
    # At least one keyword should be found
    assert len(found_keywords) > 0, f"Expected keywords {expected_keywords} not found in response: {response_content[:200]}..."
    return True

@pytest.mark.asyncio
async def test_golden_data_transunion_question(client, snapshot):
    """
    Golden Data Test: TransUnion subscriber code question
    Expected: Information about adding TransUnion subscriber codes to e-OSCAR
    """
    question = "I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSCAR?"
    expected_keywords = ["transunion", "subscriber", "code", "e-oscar", "add"]
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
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
    
    # Validate expected content
    validate_answer(result["message"]["content"], expected_keywords)
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "transunion_question.json")
    
    # Print for manual verification
    print(f"\nQuestion: {question}")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_operator_roles(client, snapshot):
    """
    Golden Data Test: Operator roles question
    Expected: Information about operator roles and permissions
    """
    question = "What roles should I assign to my operators?"
    expected_keywords = ["roles", "operators", "assign", "permissions"]
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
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
    
    # Validate expected content
    validate_answer(result["message"]["content"], expected_keywords)
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "operator_roles.json")
    
    print(f"\nQuestion: {question}")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_skill_based_routing(client, snapshot):
    """
    Golden Data Test: Skill-Based Routing question
    Expected: Information about skill-based routing functionality
    """
    question = "What is Skill-Based Routing?"
    expected_keywords = ["skill", "routing", "based", "disputes"]
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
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
    
    # Validate expected content
    validate_answer(result["message"]["content"], expected_keywords)
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "skill_based_routing.json")
    
    print(f"\nQuestion: {question}")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_consumer_disputes(client, snapshot):
    """
    Golden Data Test: Consumer disputes (ACDVs) question
    Expected: Information about accessing consumer disputes in e-OSCAR
    """
    question = "How can I access consumer disputes (ACDVs) in e-OSCAR?"
    expected_keywords = ["consumer", "disputes", "acdv", "e-oscar", "access"]
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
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
    
    # Validate expected content
    validate_answer(result["message"]["content"], expected_keywords)
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "consumer_disputes.json")
    
    print(f"\nQuestion: {question}")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

@pytest.mark.asyncio
async def test_golden_data_response_codes(client, snapshot):
    """
    Golden Data Test: e-OSCAR Response Codes question
    Expected: Information about various e-OSCAR response codes
    """
    question = "What are the various e-OSCAR Response Codes?"
    expected_keywords = ["response", "codes", "e-oscar", "various"]
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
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
    
    # Validate expected content
    validate_answer(result["message"]["content"], expected_keywords)
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "response_codes.json")
    
    print(f"\nQuestion: {question}")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")

# Test different retrieval modes
@pytest.mark.asyncio
async def test_golden_data_vector_mode(client, snapshot):
    """
    Golden Data Test: TransUnion question with vector search
    """
    question = "I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSCAR?"
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "vectors"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "transunion_vector_mode.json")
    
    print(f"\nQuestion (Vector Mode): {question}")
    print(f"Answer: {result['message']['content']}")

@pytest.mark.asyncio
async def test_golden_data_text_mode(client, snapshot):
    """
    Golden Data Test: TransUnion question with text search
    """
    question = "I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSCAR?"
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "text"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "transunion_text_mode.json")
    
    print(f"\nQuestion (Text Mode): {question}")
    print(f"Answer: {result['message']['content']}")

# Test error scenarios
@pytest.mark.asyncio
async def test_golden_data_invalid_question(client, snapshot):
    """
    Golden Data Test: Invalid question that should return "I don't know"
    """
    question = "This is not a real question about our documents or e-OSCAR system"
    
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": question, "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Should return "I don't know" response
    response_content = result["message"]["content"].lower()
    assert any(phrase in response_content for phrase in ["don't know", "don't have", "not found", "no information"])
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "invalid_question.json")
    
    print(f"\nQuestion (Invalid): {question}")
    print(f"Answer: {result['message']['content']}")

# Test multi-turn conversation
@pytest.mark.asyncio
async def test_golden_data_conversation_history(client, snapshot):
    """
    Golden Data Test: Multi-turn conversation
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "What is Skill-Based Routing?", "role": "user"},
                {"content": "Skill-Based Routing is a system that...", "role": "assistant"},
                {"content": "How do I enable it for my operators?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "conversation_history.json")
    
    print(f"\nQuestion (Follow-up): How do I enable it for my operators?")
    print(f"Answer: {result['message']['content']}")
    print(f"Citations: {result.get('context', {}).get('data_points', {}).get('citations', [])}")




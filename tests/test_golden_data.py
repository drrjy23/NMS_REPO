import json
import pytest

# Golden Data Tests from Excel file
# Generated from: Golden Data Set (9.26.2025).xlsx


@pytest.mark.asyncio
async def test_golden_data_01(client, snapshot):
    """
    Golden Data Test #1
    Question: In this column, provide a set of questions similar in nature to what you expect to know what would t...
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "In this column, provide a set of questions similar in nature to what you expect to know what would typically be asked.  Ensure each question:1) is self-contained (sub-domain should be clear from question) 2) assumes no further context", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_01.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_02(client, snapshot):
    """
    Golden Data Test #2
    Question: Question
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "Question", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_02.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_03(client, snapshot):
    """
    Golden Data Test #3
    Question: I just started reporting data to TransUnion. How do I add my new TransUnion subscriber code to e-OSC...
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
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_03.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_04(client, snapshot):
    """
    Golden Data Test #4
    Question: When I was creating a new operator, I received an error message about her email address. Why?
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "When I was creating a new operator, I received an error message about her email address. Why?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_04.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_05(client, snapshot):
    """
    Golden Data Test #5
    Question: What roles should I assign to my operators?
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
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_05.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_06(client, snapshot):
    """
    Golden Data Test #6
    Question: What is Skill-Based Routing?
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
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_06.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_07(client, snapshot):
    """
    Golden Data Test #7
    Question: I enabled a skill but no one can find the disputes that should be in that skill. Why not?
    """
    response = await client.post(
        "/chat",
        json={
            "messages": [
                {"content": "I enabled a skill but no one can find the disputes that should be in that skill. Why not?", "role": "user"}
            ],
            "context": {
                "overrides": {"retrieval_mode": "hybrid"}
            }
        }
    )
    assert response.status_code == 200
    result = await response.get_json()
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_07.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_08(client, snapshot):
    """
    Golden Data Test #8
    Question: How can I access consumer disputes (ACDVs) in e-OSCAR?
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
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_08.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

@pytest.mark.asyncio
async def test_golden_data_09(client, snapshot):
    """
    Golden Data Test #9
    Question: What are the various e-OSCAR Response Codes?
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
    
    # Store as golden data snapshot
    snapshot.assert_match(json.dumps(result, indent=4), "golden_data_09.json")
    
    # Basic validation
    assert "message" in result
    assert "content" in result["message"]
    assert len(result["message"]["content"]) > 0

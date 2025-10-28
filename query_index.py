"""
Script to query Azure AI Search index by parent_id or sourcefile
"""
import asyncio
import json
from azure.identity.aio import AzureDeveloperCliCredential
from azure.search.documents.aio import SearchClient

async def query_documents_by_filter(search_service: str, index_name: str, filter_query: str):
    """
    Query documents from search index based on a filter query
    
    Args:
        search_service: Name of the Azure Search service
        index_name: Name of the search index
        filter_query: OData filter query (e.g., "sourcefile eq 'filename.pdf'")
    """
    # Use Azure CLI credentials
    credential = AzureDeveloperCliCredential()
    
    endpoint = f"https://{search_service}.search.windows.net/"
    
    async with SearchClient(
        endpoint=endpoint,
        index_name=index_name,
        credential=credential
    ) as search_client:
        print(f"🔍 Searching for documents with filter: {filter_query}\n")
        
        # Search for documents matching the filter
        results = await search_client.search(
            search_text="*",
            filter=filter_query,
            select=["id", "sourcefile", "parent_id", "content"],
            top=1000,
            include_total_count=True
        )
        
        result_count = await results.get_count()
        print(f"📊 Found {result_count} documents\n")
        
        if result_count == 0:
            print("✅ No documents found - index is clean!")
        else:
            print("📄 Documents found:\n")
            doc_num = 1
            async for doc in results:
                print(f"--- Document {doc_num} ---")
                print(f"ID: {doc['id']}")
                print(f"Source File: {doc.get('sourcefile', 'N/A')}")
                print(f"Parent ID: {doc.get('parent_id', 'N/A')}")
                print(f"Content Preview: {doc.get('content', 'N/A')[:100]}...")
                print()
                doc_num += 1
        
        print(f"\n✅ Total documents: {result_count}")
    
    await credential.close()

async def main():
    # Configuration
    search_service = "gptkb-er32gjyvichrq"
    index_name = "gptkbindex"
    
    # Option 1: Query by sourcefile name
    # filter_query = "sourcefile eq 'Q & A Document 4.0.xlsx'"
    
    # Option 2: Query by parent_id (more precise)
    parent_id = "aHR0cHM6Ly9zdGVyMzJnanl2aWNocnEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2NvbnRlbnQvUSUyMCYlMjBBJTIwRG9jdW1lbnQlMjA0LjAueGxzeA2"
    filter_query = f"parent_id eq '{parent_id}'"
    
    # Option 3: Query all documents (no filter)
    # filter_query = None  # Remove filter parameter if you want all docs
    
    print(f"🔍 Querying index: {index_name}")
    print(f"Filter: {filter_query}\n")
    
    await query_documents_by_filter(search_service, index_name, filter_query)

if __name__ == "__main__":
    asyncio.run(main())




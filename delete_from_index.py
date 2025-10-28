"""
Script to delete specific documents from Azure AI Search index by parent_id or sourcefile
"""
import asyncio
import os
from azure.core.credentials import AzureKeyCredential
from azure.identity.aio import AzureDeveloperCliCredential
from azure.search.documents.aio import SearchClient

async def delete_documents_by_filter(search_service: str, index_name: str, filter_query: str):
    """
    Delete documents from search index based on a filter query
    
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
        print(f"Searching for documents with filter: {filter_query}")
        
        deleted_count = 0
        while True:
            # Search for documents matching the filter
            results = await search_client.search(
                search_text="",
                filter=filter_query,
                select=["id", "sourcefile", "parent_id"],
                top=1000,
                include_total_count=True
            )
            
            result_count = await results.get_count()
            print(f"Found {result_count} documents to delete")
            
            if result_count == 0:
                break
            
            # Collect document IDs to delete
            documents_to_delete = []
            async for doc in results:
                documents_to_delete.append({"id": doc["id"]})
                print(f"  - Will delete: {doc['id']} from {doc.get('sourcefile', 'unknown')}")
            
            if len(documents_to_delete) == 0:
                break
            
            # Delete the documents
            print(f"\nDeleting {len(documents_to_delete)} documents...")
            result = await search_client.delete_documents(documents_to_delete)
            deleted_count += len(documents_to_delete)
            print(f"Deleted batch of {len(documents_to_delete)} documents")
            
            # Wait for changes to propagate
            await asyncio.sleep(2)
        
        print(f"\n✅ Total documents deleted: {deleted_count}")
    
    await credential.close()

async def main():
    # Configuration
    search_service = "gptkb-er32gjyvichrq"
    index_name = "gptkbindex"
    
    # Option 1: Delete by sourcefile name
    # filter_query = "sourcefile eq 'Q & A Document 4.0.xlsx'"
    
    # Option 2: Delete by parent_id (more precise)
    parent_id = "aHR0cHM6Ly9zdGVyMzJnanl2aWNocnEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2NvbnRlbnQvUSUyMCYlMjBBJTIwRG9jdW1lbnQlMjA0LjAueGxzeA2"
    filter_query = f"parent_id eq '{parent_id}'"
    
    print(f"🗑️  Deleting documents from index: {index_name}")
    print(f"Filter: {filter_query}\n")
    
    await delete_documents_by_filter(search_service, index_name, filter_query)
    
    print("\n✅ Deletion complete!")

if __name__ == "__main__":
    asyncio.run(main())




